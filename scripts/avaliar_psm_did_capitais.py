"""Diagnóstico de viabilidade do PSM e do DiD curto nas 27 capitais.

Estimando principal do exercício: ATT da concessão antecipada do Gás do Povo
(10 capitais em 24/11/2025) sobre a implantação operacional em novembro/2025.
O script não interpreta esse contraste como efeito de bem-estar: antes de
novembro o desfecho específico do novo programa é estruturalmente zero.
"""

from pathlib import Path

import duckdb
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from scipy.optimize import linear_sum_assignment
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "processed" / "gas_povo_analitico.duckdb"
OUT_DATA = ROOT / "data" / "processed" / "amostra_capitais_psm.parquet"
OUT_MATCH = ROOT / "data" / "processed" / "pares_capitais_psm.csv"
OUT_XLSX = ROOT / "outputs" / "diagnosticos" / "viabilidade_psm_did_capitais.xlsx"
OUT_FIG = ROOT / "outputs" / "figuras"


def smd(df: pd.DataFrame, covariates: list[str], weights: str | None = None) -> pd.Series:
    out = {}
    for col in covariates:
        t, c = df[df.early == 1], df[df.early == 0]
        wt = None if weights is None else t[weights]
        wc = None if weights is None else c[weights]
        mt = np.average(t[col], weights=wt)
        mc = np.average(c[col], weights=wc)
        vt = np.average((t[col] - mt) ** 2, weights=wt)
        vc = np.average((c[col] - mc) ** 2, weights=wc)
        out[col] = (mt - mc) / np.sqrt((vt + vc) / 2) if vt + vc > 0 else 0.0
    return pd.Series(out)


def style_workbook(path: Path) -> None:
    wb = load_workbook(path)
    for ws in wb.worksheets:
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        for cell in ws[1]:
            cell.font = Font(name="Arial", bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="1F4E78")
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.font = Font(name="Arial", size=10)
        for col in ws.columns:
            vals = [str(c.value) if c.value is not None else "" for c in col[:200]]
            ws.column_dimensions[col[0].column_letter].width = min(max(max(map(len, vals), default=0) + 2, 11), 35)
    wb.save(path)


def fit_did(df: pd.DataFrame, outcome: str, weight_col: str, label: str) -> dict:
    model = smf.wls(
        f"{outcome} ~ early + post + early:post",
        data=df,
        weights=df[weight_col],
    ).fit(cov_type="cluster", cov_kwds={"groups": df["codigo_ibge"]})
    term = "early:post"
    return {
        "desfecho": outcome,
        "amostra": label,
        "estimativa_did": model.params[term],
        "erro_padrao_cluster": model.bse[term],
        "ic95_inferior": model.conf_int().loc[term, 0],
        "ic95_superior": model.conf_int().loc[term, 1],
        "p_valor": model.pvalues[term],
        "n_observacoes": int(model.nobs),
        "n_municipios": df.codigo_ibge.nunique(),
    }


def main() -> None:
    con = duckdb.connect(str(DB), read_only=True)
    panel = con.execute("SELECT * FROM painel_medicao WHERE capital").fetchdf()
    con.close()
    panel["competencia"] = pd.to_datetime(panel["competencia"])
    panel["early"] = panel["piloto_onda_1_20251124"].astype(int)

    keys = ["codigo_ibge", "municipio", "uf", "regiao", "early"]
    base = panel[keys].drop_duplicates().set_index("codigo_ibge")
    oct25 = panel[panel.competencia == "2025-10-01"].set_index("codigo_ibge")
    pop25 = oct25["populacao"]
    cad25 = oct25["cadunico_familias"]
    # O painel consolidado contém o PIB municipal disponível em 2021; é uma
    # covariável estrutural pré-tratamento e não sofre contaminação pela política.
    pib_pre = panel.groupby("codigo_ibge")["pib_per_capita"].max()
    pre = panel[(panel.competencia >= "2024-02-01") & (panel.competencia <= "2025-10-01")].copy()
    pre = pre[pre.aux_familias_beneficiarias.notna() & pre.cadunico_familias.notna()]
    pre["aux_cobertura"] = 1000 * pre.aux_familias_beneficiarias / pre.cadunico_familias
    pre_stats = pre.groupby("codigo_ibge").agg(
        aux_cobertura_media=("aux_cobertura", "mean"),
        aux_valor_medio_pre=("aux_valor_medio", "mean"),
        aux_pct_feminino_pre=("aux_pct_responsaveis_femininas", "mean"),
    )
    sample = base.join(pre_stats).assign(
        populacao_2025=pop25,
        cadunico_2025=cad25,
        pib_per_capita_pre=pib_pre,
    ).reset_index()
    sample["log_populacao"] = np.log(sample.populacao_2025)
    sample["cadunico_por_mil_hab"] = 1000 * sample.cadunico_2025 / sample.populacao_2025
    sample["log_pib_per_capita"] = np.log(sample.pib_per_capita_pre)
    assert len(sample) == 27 and sample.early.sum() == 10
    assert not sample.isna().any().any()

    covariates = [
        "log_populacao",
        "cadunico_por_mil_hab",
        "aux_cobertura_media",
        "aux_pct_feminino_pre",
        "log_pib_per_capita",
    ]
    model = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, penalty="l2", solver="lbfgs", max_iter=10000))
    model.fit(sample[covariates], sample.early)
    sample["pscore"] = model.predict_proba(sample[covariates])[:, 1]
    sample["logit_pscore"] = np.log(sample.pscore / (1 - sample.pscore))
    sample["peso_overlap"] = np.where(sample.early == 1, 1 - sample.pscore, sample.pscore)

    treated = sample[sample.early == 1].copy()
    control = sample[sample.early == 0].copy()
    support_low = max(treated.pscore.min(), control.pscore.min())
    support_high = min(treated.pscore.max(), control.pscore.max())
    sample["suporte_comum"] = sample.pscore.between(support_low, support_high)
    caliper = 0.2 * sample.logit_pscore.std(ddof=1)
    costs = np.abs(treated.logit_pscore.to_numpy()[:, None] - control.logit_pscore.to_numpy()[None, :])
    rows, cols = linear_sum_assignment(costs)
    pairs = pd.DataFrame(
        {
            "tratado_codigo": treated.iloc[rows].codigo_ibge.to_numpy(),
            "tratado_capital": treated.iloc[rows].municipio.to_numpy(),
            "controle_codigo": control.iloc[cols].codigo_ibge.to_numpy(),
            "controle_capital": control.iloc[cols].municipio.to_numpy(),
            "distancia_logit": costs[rows, cols],
        }
    )
    pairs["dentro_caliper"] = pairs.distancia_logit <= caliper
    valid_ids = set(pairs.loc[pairs.dentro_caliper, "tratado_codigo"]) | set(pairs.loc[pairs.dentro_caliper, "controle_codigo"])
    sample["peso_match"] = sample.codigo_ibge.isin(valid_ids).astype(float)

    balance = pd.DataFrame(
        {
            "covariavel": covariates,
            "smd_bruto": smd(sample, covariates).values,
            "smd_overlap": smd(sample, covariates, "peso_overlap").values,
            "smd_match": smd(sample[sample.peso_match > 0], covariates).values if valid_ids else np.nan,
        }
    )
    ess_t = sample.loc[sample.early == 1, "peso_overlap"]
    ess_c = sample.loc[sample.early == 0, "peso_overlap"]
    ess = lambda w: float(w.sum() ** 2 / (w.pow(2).sum()))

    # DiD operacional: outubro é zero estrutural; novembro contém a primeira onda.
    did = panel[panel.competencia.isin(pd.to_datetime(["2025-10-01", "2025-11-01"]))].copy()
    did["post"] = (did.competencia == "2025-11-01").astype(int)
    did["retiradas_por_mil_cadunico"] = 1000 * did.gas_retiradas.fillna(0) / did.cadunico_familias
    did["emitidos_por_mil_cadunico"] = 1000 * did.vis_familias_vale_emitido.fillna(0) / did.cadunico_familias
    did = did.merge(sample[["codigo_ibge", "peso_overlap", "peso_match"]], on="codigo_ibge", validate="many_to_one")
    did_results = []
    for outcome in ["retiradas_por_mil_cadunico", "emitidos_por_mil_cadunico"]:
        did_results.append(fit_did(did, outcome, "peso_overlap", "Overlap weighting, 27 capitais"))
        matched = did[did.peso_match > 0].copy()
        if matched.codigo_ibge.nunique() >= 4:
            did_results.append(fit_did(matched, outcome, "peso_match", "Pareamento sem reposição dentro do caliper"))
    did_results = pd.DataFrame(did_results)

    # Placebo agosto-outubro/2025 e teste de inclinação diferencial prévia.
    placebo = panel[panel.competencia.isin(pd.to_datetime(["2025-08-01", "2025-10-01"]))].copy()
    placebo["post"] = (placebo.competencia == "2025-10-01").astype(int)
    placebo["aux_cobertura"] = 1000 * placebo.aux_familias_beneficiarias / placebo.cadunico_familias
    placebo = placebo.merge(sample[["codigo_ibge", "peso_overlap"]], on="codigo_ibge", validate="many_to_one")
    placebo_result = fit_did(placebo, "aux_cobertura", "peso_overlap", "Placebo Auxílio Gás: ago–out/2025")

    trends = pre.merge(sample[["codigo_ibge", "early", "peso_overlap"]], on="codigo_ibge", suffixes=("", "_base"), validate="many_to_one")
    dates = sorted(trends.competencia.unique())
    date_index = {d: i for i, d in enumerate(dates)}
    trends["t"] = trends.competencia.map(date_index).astype(float)
    trend_model = smf.wls(
        "aux_cobertura ~ C(codigo_ibge) + C(competencia) + early_base:t",
        data=trends,
        weights=trends.peso_overlap,
    ).fit(cov_type="cluster", cov_kwds={"groups": trends.codigo_ibge})
    trend_term = "early_base:t"
    trend_result = pd.DataFrame([{
        "teste": "Inclinação diferencial prévia no Auxílio Gás",
        "estimativa_por_bimestre": trend_model.params[trend_term],
        "erro_padrao_cluster": trend_model.bse[trend_term],
        "p_valor": trend_model.pvalues[trend_term],
        "n_periodos": len(dates),
        "n_capitais": trends.codigo_ibge.nunique(),
    }])

    sensitivity = []
    for c_value in [0.1, 1.0, 10.0]:
        mod = make_pipeline(StandardScaler(), LogisticRegression(C=c_value, penalty="l2", solver="lbfgs", max_iter=10000))
        mod.fit(sample[covariates], sample.early)
        ps = mod.predict_proba(sample[covariates])[:, 1]
        sensitivity.append({
            "C_regularizacao": c_value,
            "ps_min_tratado": ps[sample.early.eq(1)].min(),
            "ps_max_tratado": ps[sample.early.eq(1)].max(),
            "ps_min_controle": ps[sample.early.eq(0)].min(),
            "ps_max_controle": ps[sample.early.eq(0)].max(),
            "tratados_no_suporte": int(((ps[sample.early.eq(1)] >= max(ps[sample.early.eq(1)].min(), ps[sample.early.eq(0)].min())) & (ps[sample.early.eq(1)] <= min(ps[sample.early.eq(1)].max(), ps[sample.early.eq(0)].max()))).sum()),
        })
    sensitivity = pd.DataFrame(sensitivity)

    diagnostics = pd.DataFrame([
        ["Capitais tratadas na primeira onda", int(sample.early.sum())],
        ["Capitais de comparação", int((1 - sample.early).sum())],
        ["Limite inferior do suporte comum", support_low],
        ["Limite superior do suporte comum", support_high],
        ["Tratadas dentro do suporte comum", int(sample.loc[sample.early == 1, "suporte_comum"].sum())],
        ["Controles dentro do suporte comum", int(sample.loc[sample.early == 0, "suporte_comum"].sum())],
        ["Caliper (0,2 DP do logit)", caliper],
        ["Pares válidos no caliper", int(pairs.dentro_caliper.sum())],
        ["Maior |SMD| bruto", balance.smd_bruto.abs().max()],
        ["Maior |SMD| overlap", balance.smd_overlap.abs().max()],
        ["Maior |SMD| pareado", balance.smd_match.abs().max()],
        ["ESS tratadas - overlap", ess(ess_t)],
        ["ESS controles - overlap", ess(ess_c)],
    ], columns=["diagnostico", "valor"])

    OUT_DATA.parent.mkdir(parents=True, exist_ok=True)
    sample.to_parquet(OUT_DATA, index=False)
    pairs.to_csv(OUT_MATCH, index=False, encoding="utf-8-sig")
    OUT_XLSX.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(OUT_XLSX, engine="openpyxl") as writer:
        diagnostics.to_excel(writer, sheet_name="Diagnósticos", index=False)
        sample.to_excel(writer, sheet_name="Escores capitais", index=False)
        balance.to_excel(writer, sheet_name="Balanceamento", index=False)
        pairs.to_excel(writer, sheet_name="Pares", index=False)
        did_results.to_excel(writer, sheet_name="DiD curto", index=False)
        pd.DataFrame([placebo_result]).to_excel(writer, sheet_name="Placebo", index=False)
        trend_result.to_excel(writer, sheet_name="Pré-tendência", index=False)
        sensitivity.to_excel(writer, sheet_name="Sensibilidade PS", index=False)
    style_workbook(OUT_XLSX)

    OUT_FIG.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bins = np.linspace(0, 1, 11)
    ax.hist(control.pscore, bins=bins, alpha=.65, label="17 capitais posteriores", color="#7A8A99")
    ax.hist(treated.pscore, bins=bins, alpha=.75, label="10 capitais antecipadas", color="#C44E52")
    ax.axvspan(support_low, support_high, color="#55A868", alpha=.12, label="Suporte comum")
    ax.set(xlabel="Escore de propensão estimado", ylabel="Número de capitais", title="Sobreposição limitada entre as ondas de implantação")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT_FIG / "pscore_capitais.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.8))
    y = np.arange(len(balance))
    ax.scatter(balance.smd_bruto.abs(), y, label="Bruto", color="#C44E52")
    ax.scatter(balance.smd_overlap.abs(), y, label="Overlap weighting", color="#4C72B0")
    ax.scatter(balance.smd_match.abs(), y, label="Pareado", color="#55A868")
    ax.axvline(.1, color="black", linestyle="--", linewidth=1)
    ax.set_yticks(y, balance.covariavel)
    ax.set(xlabel="Diferença média padronizada absoluta", title="Balanceamento das covariáveis pré-tratamento")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT_FIG / "love_plot_capitais.png", dpi=180)
    plt.close(fig)

    print(diagnostics.to_string(index=False))
    print("\nDiD:\n", did_results.to_string(index=False))
    print("\nPlacebo:\n", pd.DataFrame([placebo_result]).to_string(index=False))
    print("\nPré-tendência:\n", trend_result.to_string(index=False))


if __name__ == "__main__":
    main()

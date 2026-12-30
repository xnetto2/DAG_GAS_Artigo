"""Gera figuras adicionais para o esboço do artigo."""

from pathlib import Path

import duckdb
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "processed" / "gas_povo_analitico.duckdb"
SAMPLE = ROOT / "data" / "processed" / "amostra_capitais_psm.parquet"
OUT = ROOT / "outputs" / "figuras"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(DB), read_only=True)
    panel = con.execute("SELECT * FROM painel_medicao").fetchdf()
    con.close()
    panel["competencia"] = pd.to_datetime(panel["competencia"])

    coverage = (
        panel.loc[panel.competencia >= "2025-11-01"]
        .groupby("competencia", as_index=False)
        .agg(
            municipios=("vis_familias_beneficiarias", lambda x: int(x.notna().sum())),
            emitidos=("vis_familias_vale_emitido", "sum"),
            retiradas=("gas_retiradas", "sum"),
        )
    )
    coverage = coverage[coverage.competencia <= "2026-11-01"]

    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.plot(coverage.competencia, coverage.municipios, marker="o", color="#2F5D7C", linewidth=2.2)
    ax.fill_between(coverage.competencia, coverage.municipios, color="#2F5D7C", alpha=.12)
    for date, label in [("2025-11-01", "10 capitais"), ("2026-01-01", "27 capitais"),
                        ("2026-02-01", "5.569 municípios"), ("2026-05-01", "5.571 municípios")]:
        row = coverage[coverage.competencia == date]
        if not row.empty:
            ax.annotate(label, (pd.Timestamp(date), row.municipios.iloc[0]), xytext=(0, 10),
                        textcoords="offset points", ha="center", fontsize=9)
    ax.set_title("A implantação concentrou-se em poucas ondas administrativas")
    ax.set_ylabel("Municípios com registro no VIS DATA")
    ax.set_xlabel("")
    ax.spines[["top", "right"]].set_visible(False)
    fig.autofmt_xdate(rotation=0)
    fig.tight_layout()
    fig.savefig(OUT / "ondas_implantacao_municipios.png", dpi=220)
    plt.close(fig)

    sample = pd.read_parquet(SAMPLE)[["codigo_ibge", "early", "peso_overlap"]]
    caps = panel[panel.capital & panel.competencia.isin(pd.to_datetime(["2025-10-01", "2025-11-01"]))].copy()
    caps = caps.merge(sample, on="codigo_ibge", validate="many_to_one")
    caps["emitidos_por_mil"] = 1000 * caps.vis_familias_vale_emitido.fillna(0) / caps.cadunico_familias
    caps["retiradas_por_mil"] = 1000 * caps.gas_retiradas.fillna(0) / caps.cadunico_familias
    rows = []
    for (early, competencia), group in caps.groupby(["early", "competencia"]):
        for outcome in ["emitidos_por_mil", "retiradas_por_mil"]:
            rows.append({"early": early, "competencia": competencia, "outcome": outcome,
                         "media": np.average(group[outcome], weights=group.peso_overlap)})
    means = pd.DataFrame(rows)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5), sharex=True)
    labels = {0: "17 capitais posteriores", 1: "10 capitais antecipadas"}
    colors = {0: "#7A8A99", 1: "#C44E52"}
    titles = {"emitidos_por_mil": "Vales emitidos", "retiradas_por_mil": "Retiradas"}
    for ax, outcome in zip(axes, ["emitidos_por_mil", "retiradas_por_mil"]):
        sub = means[means.outcome == outcome]
        for early in [0, 1]:
            g = sub[sub.early == early]
            ax.plot(g.competencia, g.media, marker="o", linewidth=2.2,
                    label=labels[early], color=colors[early])
        ax.set_title(titles[outcome])
        ax.set_ylabel("Por mil famílias do CadÚnico")
        ax.set_xticks(pd.to_datetime(["2025-10-01", "2025-11-01"]), ["out./2025", "nov./2025"])
        ax.spines[["top", "right"]].set_visible(False)
    axes[1].legend(frameon=False, loc="upper left")
    fig.suptitle("O DiD curto registra a abertura administrativa, não uma tendência contrafactual")
    fig.tight_layout()
    fig.savefig(OUT / "did_operacional_capitais.png", dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    main()

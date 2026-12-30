"""Integra as exportações municipais do Vis Data ao painel analítico.

Os CSV brutos permanecem imutáveis. As saídas incluem a série municipal
normalizada, um painel de medição para o período comum e uma auditoria XLSX.
"""

from pathlib import Path

import duckdb
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw" / "mds_visdata" / "municipios"
NATIONAL = ROOT / "data" / "processed" / "visdata_gas_povo_brasil_mes.parquet"
PANEL = ROOT / "data" / "processed" / "painel_identificacao.parquet"
DB = ROOT / "data" / "processed" / "gas_povo_analitico.duckdb"
OUT_VIS = ROOT / "data" / "processed" / "visdata_gas_povo_municipio_mes.parquet"
OUT_PANEL = ROOT / "data" / "processed" / "painel_medicao.parquet"
AUDIT_XLSX = ROOT / "outputs" / "diagnosticos" / "auditoria_visdata_municipios.xlsx"


COLS = [
    "codigo_visdata",
    "municipio_visdata",
    "uf",
    "referencia",
    "vis_familias_beneficiarias",
    "vis_pessoas_beneficiarias",
    "vis_responsaveis_mulheres",
    "vis_responsaveis_homens",
    "vis_valor_vale",
    "vis_familias_vale_emitido",
    "vis_valor_disponibilizado",
    "vis_pct_responsavel_mulher",
]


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
            values = [str(c.value) if c.value is not None else "" for c in col[:200]]
            width = min(max(max(map(len, values), default=0) + 2, 11), 34)
            ws.column_dimensions[col[0].column_letter].width = width
    wb.save(path)


def main() -> None:
    files = sorted(RAW_DIR.glob("visdata3_municipios_??.csv"))
    assert len(files) == 27, f"Esperados 27 arquivos de UF; encontrados {len(files)}"

    parts = []
    file_audit = []
    for path in files:
        df = pd.read_csv(path, encoding="cp1252", dtype=str)
        assert len(df.columns) == 12, f"Esquema inesperado: {path.name}"
        df.columns = COLS
        uf_file = path.stem[-2:]
        assert set(df["uf"]) == {uf_file}, f"UF divergente em {path.name}"
        parts.append(df)
        file_audit.append({"arquivo": path.name, "uf": uf_file, "linhas": len(df)})

    vis = pd.concat(parts, ignore_index=True)
    vis["competencia"] = pd.to_datetime(vis.pop("referencia"), format="%m/%Y")
    int_cols = [
        "vis_familias_beneficiarias",
        "vis_pessoas_beneficiarias",
        "vis_responsaveis_mulheres",
        "vis_responsaveis_homens",
        "vis_familias_vale_emitido",
    ]
    float_cols = ["vis_valor_vale", "vis_valor_disponibilizado", "vis_pct_responsavel_mulher"]
    for col in int_cols:
        vis[col] = pd.to_numeric(vis[col], errors="raise").astype("int64")
    for col in float_cols:
        vis[col] = pd.to_numeric(vis[col].str.replace(",", ".", regex=False), errors="raise")

    assert not vis.duplicated(["codigo_visdata", "competencia"]).any()
    assert vis["codigo_visdata"].nunique() == 5571
    assert (vis["vis_responsaveis_mulheres"] + vis["vis_responsaveis_homens"] == vis["vis_familias_beneficiarias"]).all()
    vis["dif_validacao_valor"] = (
        vis["vis_valor_vale"] * vis["vis_familias_vale_emitido"] - vis["vis_valor_disponibilizado"]
    )
    assert vis["dif_validacao_valor"].abs().max() <= 2.0

    db = duckdb.connect(str(DB))
    dim = db.execute("SELECT codigo_ibge, municipio, uf FROM dim_municipio").fetchdf()
    dim["codigo_visdata"] = dim["codigo_ibge"].str[:6]
    vis = vis.merge(dim, on=["codigo_visdata", "uf"], how="left", validate="many_to_one", indicator=True)
    assert (vis["_merge"] == "both").all()
    vis = vis.drop(columns="_merge").sort_values(["codigo_ibge", "competencia"])
    OUT_VIS.parent.mkdir(parents=True, exist_ok=True)
    vis.to_parquet(OUT_VIS, index=False)

    panel = pd.read_parquet(PANEL)
    measure_cols = [c for c in vis.columns if c.startswith("vis_")]
    panel = panel.merge(
        vis[["codigo_ibge", "competencia", *measure_cols]],
        on=["codigo_ibge", "competencia"],
        how="left",
        validate="one_to_one",
    )
    panel["vis_fonte_disponivel"] = panel["vis_familias_beneficiarias"].notna()
    panel["vis_taxa_emissao"] = panel["vis_familias_vale_emitido"] / panel["vis_familias_beneficiarias"]
    panel["gas_retiradas_por_vale_emitido_mes"] = panel["gas_retiradas"] / panel["vis_familias_vale_emitido"].replace(0, pd.NA)
    panel["gas_valor_retirado_por_disponibilizado_mes"] = panel["gas_valor_total"] / panel["vis_valor_disponibilizado"].replace(0, pd.NA)
    panel.to_parquet(OUT_PANEL, index=False)

    coverage = (
        vis.groupby("competencia")
        .agg(
            municipios=("codigo_ibge", "nunique"),
            ufs=("uf", "nunique"),
            familias_beneficiarias=("vis_familias_beneficiarias", "sum"),
            familias_vale_emitido=("vis_familias_vale_emitido", "sum"),
            valor_disponibilizado=("vis_valor_disponibilizado", "sum"),
        )
        .reset_index()
    )
    national = pd.read_parquet(NATIONAL)
    reconciliation = coverage.merge(national, on="competencia", how="outer", suffixes=("_municipios", "_brasil"))
    for metric in ["familias_beneficiarias", "familias_vale_emitido", "valor_disponibilizado"]:
        reconciliation[f"dif_{metric}"] = reconciliation[f"{metric}_municipios"] - reconciliation[f"{metric}_brasil"]

    summary = pd.DataFrame(
        [
            ["Arquivos de UF", len(files)],
            ["Linhas município-mês", len(vis)],
            ["Municípios distintos", vis["codigo_ibge"].nunique()],
            ["Competências", vis["competencia"].nunique()],
            ["Duplicatas na chave", int(vis.duplicated(["codigo_ibge", "competencia"]).sum())],
            ["Códigos sem correspondência IBGE", int(vis["codigo_ibge"].isna().sum())],
            ["Registros com diferença monetária > R$ 0,01", int((vis["dif_validacao_valor"].abs() > 0.011).sum())],
            ["Maior diferença monetária absoluta (R$)", float(vis["dif_validacao_valor"].abs().max())],
            ["Início", vis["competencia"].min().strftime("%m/%Y")],
            ["Fim", vis["competencia"].max().strftime("%m/%Y")],
        ],
        columns=["verificacao", "resultado"],
    )
    AUDIT_XLSX.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(AUDIT_XLSX, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="Resumo", index=False)
        coverage.to_excel(writer, sheet_name="Cobertura mensal", index=False)
        reconciliation.to_excel(writer, sheet_name="Reconciliação Brasil", index=False)
        pd.DataFrame(file_audit).to_excel(writer, sheet_name="Arquivos UF", index=False)
        vis[["codigo_visdata", "codigo_ibge", "municipio_visdata", "municipio", "uf"]].drop_duplicates().to_excel(
            writer, sheet_name="Mapa códigos", index=False
        )
    style_workbook(AUDIT_XLSX)

    db.execute("CREATE OR REPLACE TABLE visdata_gas_povo_municipio_mes AS SELECT * FROM read_parquet(?)", [str(OUT_VIS)])
    db.execute("CREATE OR REPLACE TABLE painel_medicao AS SELECT * FROM read_parquet(?)", [str(OUT_PANEL)])
    db.close()
    print(f"Série municipal: {len(vis):,} linhas, {vis.codigo_ibge.nunique():,} municípios")
    print(f"Painel de medição: {len(panel):,} linhas")
    print(f"Auditoria: {AUDIT_XLSX}")


if __name__ == "__main__":
    main()

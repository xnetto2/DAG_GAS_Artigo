"""Normaliza a exportação nacional do Vis Data e reconcilia-a com a CGU.

O arquivo bruto é preservado. A série do Vis Data tem granularidade Brasil-mês
e, portanto, não é incorporada ao painel município-mês nem usada como fonte de
variação para pareamento/DiD.
"""

from pathlib import Path

import duckdb
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "mds_visdata" / "visdata3-download-25-12-2026 171327.csv"
PANEL = ROOT / "data" / "processed" / "painel_identificacao.parquet"
OUT = ROOT / "data" / "processed" / "visdata_gas_povo_brasil_mes.parquet"
AUDIT = ROOT / "outputs" / "diagnosticos" / "reconciliacao_visdata_cgu.csv"
DB = ROOT / "data" / "processed" / "gas_povo_analitico.duckdb"


def main() -> None:
    df = pd.read_csv(RAW, encoding="cp1252", dtype=str)
    assert df.shape[1] == 8, f"Esquema inesperado no Vis Data: {df.shape[1]} colunas"

    df.columns = [
        "referencia",
        "familias_beneficiarias",
        "pessoas_beneficiarias",
        "responsaveis_mulheres",
        "responsaveis_homens",
        "familias_vale_emitido",
        "valor_disponibilizado",
        "pct_responsavel_mulher",
    ]
    df["competencia"] = pd.to_datetime(df.pop("referencia"), format="%m/%Y")
    inteiros = [
        "familias_beneficiarias",
        "pessoas_beneficiarias",
        "responsaveis_mulheres",
        "responsaveis_homens",
        "familias_vale_emitido",
    ]
    for col in inteiros:
        df[col] = pd.to_numeric(df[col], errors="raise").astype("int64")
    for col in ["valor_disponibilizado", "pct_responsavel_mulher"]:
        df[col] = pd.to_numeric(df[col].str.replace(",", ".", regex=False), errors="raise")

    assert df["competencia"].is_unique
    assert (df["responsaveis_mulheres"] + df["responsaveis_homens"] == df["familias_beneficiarias"]).all()
    pct = 100 * df["responsaveis_mulheres"] / df["familias_beneficiarias"]
    assert ((pct - df["pct_responsavel_mulher"]).abs() <= 0.011).all()
    df = df.sort_values("competencia")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(OUT, index=False)

    con = duckdb.connect()
    cgu = con.execute(
        """
        SELECT competencia,
               sum(gas_retiradas) AS retiradas_cgu,
               sum(gas_valor_total) AS valor_retirado_cgu
        FROM read_parquet(?)
        GROUP BY competencia
        """,
        [str(PANEL)],
    ).fetchdf()
    audit = df.merge(cgu, on="competencia", how="left", validate="one_to_one")
    audit["retiradas_por_vale_emitido"] = audit["retiradas_cgu"] / audit["familias_vale_emitido"]
    audit["valor_retirado_por_disponibilizado"] = (
        audit["valor_retirado_cgu"] / audit["valor_disponibilizado"]
    )
    AUDIT.parent.mkdir(parents=True, exist_ok=True)
    audit.to_csv(AUDIT, index=False, encoding="utf-8-sig", date_format="%Y-%m-%d")

    db = duckdb.connect(str(DB))
    db.execute("CREATE OR REPLACE TABLE visdata_gas_povo_brasil_mes AS SELECT * FROM read_parquet(?)", [str(OUT)])
    db.execute("CREATE OR REPLACE TABLE reconciliacao_visdata_cgu AS SELECT * FROM read_csv_auto(?)", [str(AUDIT)])
    db.close()

    print(f"Vis Data: {len(df)} meses ({df.competencia.min():%m/%Y}–{df.competencia.max():%m/%Y})")
    print(f"Parquet: {OUT}")
    print(f"Auditoria: {AUDIT}")


if __name__ == "__main__":
    main()

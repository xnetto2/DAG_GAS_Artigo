"""Constrói painel município-mês para auditoria de adoção e desenho causal.

Os arquivos em data/raw são somente leitura. As saídas são recriadas em
data/processed e outputs/diagnosticos.
"""

from __future__ import annotations

import json
import re
import tempfile
import unicodedata
import zipfile
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
DIAG = ROOT / "outputs" / "diagnosticos"


def normalizar_nome(valor: object) -> str:
    texto = "" if pd.isna(valor) else str(valor).upper().strip()
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    texto = re.sub(r"[^A-Z0-9]", "", texto)
    return texto


def municipio_dim() -> pd.DataFrame:
    registros = json.loads((RAW / "ibge" / "municipios.json").read_text(encoding="utf-8"))
    rows = []
    for x in registros:
        if x.get("microrregiao"):
            uf = x["microrregiao"]["mesorregiao"]["UF"]
        else:
            uf = x["regiao-imediata"]["regiao-intermediaria"]["UF"]
        regiao = uf["regiao"]
        rows.append(
            {
                "codigo_ibge": str(x["id"]),
                "codigo_mds": str(x["id"])[:6],
                "municipio": x["nome"],
                "uf": uf["sigla"],
                "codigo_uf": uf["id"],
                "regiao": regiao["nome"],
                "regiao_sigla": regiao["sigla"],
                "nome_normalizado": normalizar_nome(x["nome"]),
            }
        )
    out = pd.DataFrame(rows)
    assert len(out) == 5_571 and out["codigo_ibge"].is_unique
    assert out["codigo_mds"].is_unique
    assert not out.duplicated(["uf", "nome_normalizado"]).any()
    return out


def ler_mds(nome: str) -> pd.DataFrame:
    return pd.read_csv(RAW / "mds_visdata" / nome, encoding="latin1", dtype=str)


def numero_br(valor: pd.Series) -> pd.Series:
    texto = valor.astype("string").str.strip()
    texto = texto.str.replace(r"\s+", "", regex=True)
    # Vis Data observado usa inteiros; a rotina também aceita decimal brasileiro.
    com_virgula = texto.str.contains(",", na=False)
    texto.loc[com_virgula] = (
        texto.loc[com_virgula].str.replace(".", "", regex=False).str.replace(",", ".", regex=False)
    )
    return pd.to_numeric(texto, errors="coerce")


def preparar_mds(dim: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    aux = ler_mds("auxilio_gas_municipio_202112_202512.csv")
    aux.columns = [normalizar_nome(c) for c in aux.columns]
    ren_aux = {
        "CODIGO": "codigo_mds",
        "REFERENCIA": "competencia_txt",
        "FAMILIASBENEFICIARIASDOAUXILIOGAS": "aux_familias_beneficiarias",
        "VALORTOTALREPASSADOASFAMILIASBENEFICIARIASDOAUXILIOGAS": "aux_valor_total",
        "VALORMEDIODOBENEFICIOAUXILIOGAS": "aux_valor_medio",
        "PESSOASBENEFICIARIASDOAUXILIOGAS": "aux_pessoas_beneficiarias",
        "RESPONSAVEISFAMILIARESDOSEXOFEMININOBENEFICIARIASDOAUXILIOGAS": "aux_responsaveis_femininas",
        "PERCENTUALDERESPONSAVEISFAMILIARESDOSEXOFEMININO": "aux_pct_responsaveis_femininas",
    }
    faltantes = set(ren_aux) - set(aux.columns)
    if faltantes:
        raise ValueError(f"Colunas ausentes no Auxílio Gás: {sorted(faltantes)}")
    aux = aux.rename(columns=ren_aux)
    aux["competencia"] = pd.to_datetime(aux["competencia_txt"], format="%m/%Y")
    for c in [x for x in ren_aux.values() if x.startswith("aux_")]:
        aux[c] = numero_br(aux[c])
    aux = aux.merge(dim[["codigo_mds", "codigo_ibge"]], on="codigo_mds", how="left", validate="many_to_one")
    assert aux["codigo_ibge"].notna().all()
    aux = aux[["codigo_ibge", "competencia"] + [x for x in aux.columns if x.startswith("aux_")]]
    assert not aux.duplicated(["codigo_ibge", "competencia"]).any()

    cad = ler_mds("cadunico_familias_municipio.csv")
    cad.columns = [normalizar_nome(c) for c in cad.columns]
    cad = cad.rename(
        columns={
            "CODIGO": "codigo_mds",
            "REFERENCIA": "competencia_txt",
            "NUMEROTOTALDEFAMILIASCADASTRADASNOCADASTROUNICO": "cadunico_familias",
        }
    )
    requeridas = {"codigo_mds", "competencia_txt", "cadunico_familias"}
    if not requeridas.issubset(cad.columns):
        raise ValueError(f"Colunas ausentes no CadÚnico: {sorted(requeridas-set(cad.columns))}")
    cad["competencia"] = pd.to_datetime(cad["competencia_txt"], format="%m/%Y")
    cad["cadunico_familias"] = numero_br(cad["cadunico_familias"])
    cad = cad.merge(dim[["codigo_mds", "codigo_ibge"]], on="codigo_mds", how="left", validate="many_to_one")
    assert cad["codigo_ibge"].notna().all()
    cad = cad[["codigo_ibge", "competencia", "cadunico_familias"]]
    assert not cad.duplicated(["codigo_ibge", "competencia"]).any()
    return aux, cad


def agregar_gas_povo(dim: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    # Denominações históricas/ortografias da CGU conciliadas com o cadastro IBGE atual.
    aliases = {
        "SERIDO": "SAOVICENTEDOSERIDO", "MUQUEMDESAOFRANCISCO": "MUQUEMDOSAOFRANCISCO",
        "GRACHOCARDOSO": "GRACCHOCARDOSO", "ARES": "AREZ", "SAOLUIZ": "SAOLUIZDOANAUA",
        "SANTAISABELDOPARA": "SANTAIZABELDOPARA", "GOVERNADOREDISONLOBAO": "RIBAMARFIQUENE",
        "ELDORADODOSCARAJAS": "ELDORADODOCARAJAS", "DONAEUSEBIA": "DONAEUZEBIA",
        "FLORINIA": "FLORINEA", "SANTOANTONIODOLEVERGER": "SANTOANTONIODELEVERGER",
        "ITAPAGE": "ITAPAJE", "POXOREO": "POXOREU",
        "SERRACAIADAEXPRESIDENTEJUSCELINO": "SERRACAIADA", "LAGOADOITAENGA": "LAGOADEITAENGA",
        "AMPARODESAOFRANCISCO": "AMPARODOSAOFRANCISCO", "CAMPOGRANDEEXAUGUSTOSEVERO": "CAMPOGRANDE",
        "PARATI": "PARATY", "SAOTHOMEDASLETRAS": "SAOTOMEDASLETRAS",
        "SAOLUISDOPARAITINGA": "SAOLUIZDOPARAITINGA", "IGUARACI": "IGUARACY",
        "SAODOMINGOSDEPOMBAL": "SAODOMINGOS", "BARAODEMONTEALTO": "BARAODOMONTEALTO",
        "BRASOPOLIS": "BRAZOPOLIS", "SANTATERESINHA": "SANTATEREZINHA",
        "FORTALEZADOTABOCAO": "TABOCAO", "BELEMDESAOFRANCISCO": "BELEMDOSAOFRANCISCO",
        "ACU": "ASSU", "COUTODEMAGALHAES": "COUTOMAGALHAES",
        "SAOVALERIODANATIVIDADE": "SAOVALERIO", "TRAJANODEMORAIS": "TRAJANODEMORAES",
        "DISTRITOESTADUALDEFERNANDODENORONHA": "FERNANDODENORONHA",
    }
    partes = []
    mapas = []
    con = duckdb.connect()
    for caminho in sorted((RAW / "gas_do_povo_cgu").glob("*.zip")):
        cache = PROCESSED / f"_cache_{caminho.stem}.parquet"
        mapa_cache = PROCESSED / f"_cache_mapa_{caminho.stem}.parquet"
        if cache.exists() and mapa_cache.exists():
            mensal = pd.read_parquet(cache)
            mapas.append(pd.read_parquet(mapa_cache))
            partes.append(mensal)
            print(f"Cache {caminho.name}: {int(mensal['gas_retiradas'].sum()):,} retiradas")
            continue
        with tempfile.TemporaryDirectory(dir=PROCESSED) as td:
            with zipfile.ZipFile(caminho) as zf:
                csv_nome = next(n for n in zf.namelist() if n.lower().endswith(".csv"))
                csv_path = zf.extract(csv_nome, td)
            distintos = con.execute("""
                SELECT DISTINCT "UF" AS uf, "CÓDIGO MUNICÍPIO SIAFI" AS codigo_siafi,
                       "NOME MUNICÍPIO" AS nome_cgu
                FROM read_csv(?, delim=';', header=true, encoding='windows-1252', all_varchar=true)
            """, [csv_path]).df()
            distintos["nome_normalizado"] = distintos["nome_cgu"].map(normalizar_nome)
            distintos["nome_normalizado_original"] = distintos["nome_normalizado"]
            distintos["nome_normalizado"] = distintos["nome_normalizado"].replace(aliases)
            # "Santa Teresinha" é a grafia oficial na PB; na BA, "Santa Terezinha".
            mascara_pb = (distintos["uf"] == "PB") & (distintos["nome_normalizado_original"] == "SANTATERESINHA")
            distintos.loc[mascara_pb, "nome_normalizado"] = "SANTATERESINHA"
            distintos["metodo_conciliacao"] = np.where(
                distintos["nome_normalizado"] == distintos["nome_normalizado_original"], "nome_exato", "alias_documentado"
            )
            mapa = distintos.merge(
                dim[["uf", "nome_normalizado", "codigo_ibge"]],
                on=["uf", "nome_normalizado"], how="left", validate="many_to_one",
            )
            mapas.append(mapa)
            con.register("mapa_atual", mapa[["uf", "codigo_siafi", "codigo_ibge"]].drop_duplicates())
            mensal = con.execute("""
                WITH x AS (
                    SELECT m.codigo_ibge,
                           strptime(c."MÊS REFERÊNCIA", '%Y%m')::DATE AS competencia,
                           try_cast(replace(c."VALOR BENEFÍCIO", ',', '.') AS DOUBLE) AS valor,
                           try_cast(c."QUANTIDADE DE PESSOAS NA FAMÍLIA" AS DOUBLE) AS pessoas,
                           try_cast(c."PERÍODO VALIDADE VALE (meses)" AS DOUBLE) AS validade,
                           date_diff('day', try_strptime(c."DATA INÍCIO VIGÊNCIA VALE", '%d/%m/%Y'),
                                            try_strptime(c."DATA RETIRADA VALE", '%d/%m/%Y')) AS dias,
                           c."CNPJ ESTABELECIMENTO" AS cnpj
                    FROM read_csv(?, delim=';', header=true, encoding='windows-1252', all_varchar=true) c
                    LEFT JOIN mapa_atual m
                      ON c."UF" = m.uf AND c."CÓDIGO MUNICÍPIO SIAFI" = m.codigo_siafi
                )
                SELECT codigo_ibge, competencia, count(*)::BIGINT AS gas_retiradas,
                       sum(valor) AS gas_valor_total, avg(valor) AS gas_valor_medio,
                       count(DISTINCT cnpj)::BIGINT AS gas_revendas_distintas,
                       avg(dias) AS gas_dias_retirada_media,
                       median(dias) AS gas_dias_retirada_mediana,
                       avg(pessoas) AS gas_tamanho_familia_medio,
                       avg(validade) AS gas_validade_media_meses
                FROM x GROUP BY codigo_ibge, competencia
            """, [csv_path]).df()
        partes.append(mensal)
        mensal.to_parquet(cache, index=False)
        mapa.to_parquet(mapa_cache, index=False)
        print(f"Agregado {caminho.name}: {int(mensal['gas_retiradas'].sum()):,} retiradas")
    con.close()
    gas = pd.concat(partes, ignore_index=True)
    if gas["codigo_ibge"].isna().any():
        raise ValueError("Há registros da CGU sem conciliação municipal; consulte mapa_siafi_ibge_audit.csv")
    assert not gas.duplicated(["codigo_ibge", "competencia"]).any()
    mapa = pd.concat(mapas, ignore_index=True).drop_duplicates()
    return gas, mapa


def sidra(nome: str, valor_nome: str) -> pd.DataFrame:
    dados = json.loads((RAW / "sidra" / nome).read_text(encoding="utf-8-sig"))[1:]
    out = pd.DataFrame(dados)[["D1C", "D3C", "V"]]
    out.columns = ["codigo_ibge", "ano", valor_nome]
    out["ano"] = pd.to_numeric(out["ano"], errors="raise").astype(int)
    out[valor_nome] = pd.to_numeric(out[valor_nome], errors="coerce")
    assert not out.duplicated(["codigo_ibge", "ano"]).any()
    return out


def main() -> None:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    DIAG.mkdir(parents=True, exist_ok=True)
    dim = municipio_dim()
    aux, cad = preparar_mds(dim)
    gas, mapa_siafi = agregar_gas_povo(dim)

    meses = pd.date_range("2021-12-01", "2026-11-01", freq="MS")
    painel = dim[["codigo_ibge", "municipio", "uf", "codigo_uf", "regiao", "regiao_sigla"]].merge(
        pd.DataFrame({"competencia": meses}), how="cross"
    )
    painel = painel.merge(cad, on=["codigo_ibge", "competencia"], how="left", validate="one_to_one")
    painel = painel.merge(aux, on=["codigo_ibge", "competencia"], how="left", validate="one_to_one")
    painel = painel.merge(gas, on=["codigo_ibge", "competencia"], how="left", validate="one_to_one")

    pop = sidra("populacao_municipal_2021_2025_t6579_v9324.json", "populacao")
    pib = sidra("pib_municipal_2021_2023_t5938_v37.json", "pib_mil_reais")
    painel["ano"] = painel["competencia"].dt.year
    painel = painel.merge(pop, on=["codigo_ibge", "ano"], how="left", validate="many_to_one")
    painel = painel.merge(pib, on=["codigo_ibge", "ano"], how="left", validate="many_to_one")
    painel["pib_per_capita"] = painel["pib_mil_reais"] * 1000 / painel["populacao"]

    aux_comp = set(aux["competencia"])
    gas_comp = set(gas["competencia"])
    painel["fonte_aux_disponivel"] = painel["competencia"].isin(aux_comp)
    painel["fonte_gas_disponivel"] = painel["competencia"].isin(gas_comp)
    painel["gas_retiradas_obs"] = painel["gas_retiradas"].notna()
    # Zero é defensável apenas em competência publicada e município conciliado sem linha.
    gas_cols_soma = ["gas_retiradas", "gas_valor_total", "gas_revendas_distintas"]
    for c in gas_cols_soma:
        painel.loc[painel["fonte_gas_disponivel"] & painel[c].isna(), c] = 0

    primeira = gas.loc[gas["gas_retiradas"] > 0].groupby("codigo_ibge")["competencia"].min().rename("primeira_retirada_competencia")
    painel = painel.merge(primeira, on="codigo_ibge", how="left", validate="many_to_one")
    painel["tratado_primeira_retirada"] = (
        painel["primeira_retirada_competencia"].notna()
        & (painel["competencia"] >= painel["primeira_retirada_competencia"])
    )
    painel["tempo_evento_meses"] = (
        (painel["competencia"].dt.year - painel["primeira_retirada_competencia"].dt.year) * 12
        + painel["competencia"].dt.month - painel["primeira_retirada_competencia"].dt.month
    ).astype("Int64")
    painel["gas_retiradas_por_mil_cadunico"] = painel["gas_retiradas"] / painel["cadunico_familias"] * 1000
    painel["aux_familias_por_mil_cadunico"] = painel["aux_familias_beneficiarias"] / painel["cadunico_familias"] * 1000
    painel["gas_valor_por_familia_cadunico"] = painel["gas_valor_total"] / painel["cadunico_familias"]
    painel["aux_valor_por_familia_cadunico"] = painel["aux_valor_total"] / painel["cadunico_familias"]

    painel = painel.sort_values(["codigo_ibge", "competencia"]).reset_index(drop=True)
    assert len(painel) == 5_571 * len(meses)
    assert not painel.duplicated(["codigo_ibge", "competencia"]).any()
    assert (painel["gas_retiradas"].dropna() >= 0).all()

    painel.to_parquet(PROCESSED / "painel_municipio_mes.parquet", index=False)
    painel.to_csv(PROCESSED / "painel_municipio_mes.csv.gz", index=False, compression="gzip", encoding="utf-8")
    dim.drop(columns="nome_normalizado").to_parquet(PROCESSED / "dim_municipio.parquet", index=False)
    mapa_siafi.to_csv(PROCESSED / "mapa_siafi_ibge_audit.csv", index=False, encoding="utf-8-sig")

    # DuckDB facilita análises subsequentes sem carregar o painel em memória.
    con = duckdb.connect(str(PROCESSED / "gas_povo_analitico.duckdb"))
    con.execute("CREATE OR REPLACE TABLE painel_municipio_mes AS SELECT * FROM read_parquet(?)", [str(PROCESSED / "painel_municipio_mes.parquet")])
    con.execute("CREATE OR REPLACE TABLE dim_municipio AS SELECT * FROM read_parquet(?)", [str(PROCESSED / "dim_municipio.parquet")])
    con.execute("CREATE INDEX IF NOT EXISTS idx_painel_chave ON painel_municipio_mes(codigo_ibge, competencia)")
    con.close()

    adocao = primeira.value_counts().sort_index().rename_axis("primeira_retirada_competencia").reset_index(name="municipios")
    adocao["municipios_acumulados"] = adocao["municipios"].cumsum()
    adocao["municipios_ainda_nao_observados"] = 5_571 - adocao["municipios_acumulados"]
    adocao.to_csv(DIAG / "coortes_primeira_retirada.csv", index=False, encoding="utf-8-sig")

    resumo = {
        "linhas_painel": int(len(painel)), "municipios": int(painel.codigo_ibge.nunique()),
        "competencia_inicial": str(painel.competencia.min().date()), "competencia_final": str(painel.competencia.max().date()),
        "competencias_auxilio_gas": sorted(x.strftime("%Y-%m") for x in aux_comp),
        "competencias_gas_povo": sorted(x.strftime("%Y-%m") for x in gas_comp),
        "retiradas_gas_povo": int(gas.gas_retiradas.sum()),
        "municipios_com_retirada": int(primeira.shape[0]),
        "registros_cgu_sem_codigo_ibge": 0,
        "observacao": "Primeira retirada é proxy observacional, não data administrativa de implantação.",
    }
    (DIAG / "resumo_construcao.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2), encoding="utf-8")
    for p in PROCESSED.glob("_cache_*.parquet"):
        p.unlink()
    print(json.dumps(resumo, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

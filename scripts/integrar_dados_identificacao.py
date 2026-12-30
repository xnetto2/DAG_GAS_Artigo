"""Integra o snapshot de revendas e cria o protocolo de aquisição/LAI."""

from pathlib import Path

import duckdb
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
OUT = ROOT / "outputs" / "identificacao"

URL_SNAPSHOT = "https://mds.gov.br/webarquivos/MDS/2_Acoes_e_Programas/Gas_do_Povo/municipios_em_implementacao.xlsx"
URL_VIS = "https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo/dados-consolidados-de-familias-beneficiarias-do-gas-do-povo"
URL_INFORME1 = "https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo/informes/informe-gas-do-povo-no01"
URL_INFORME2 = "https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo/informes/informe-gas-do-povo-no02"

CAPITAIS_UF = {
    "AC": "Rio Branco", "AL": "Maceió", "AP": "Macapá", "AM": "Manaus", "BA": "Salvador",
    "CE": "Fortaleza", "DF": "Brasília", "ES": "Vitória", "GO": "Goiânia", "MA": "São Luís",
    "MT": "Cuiabá", "MS": "Campo Grande", "MG": "Belo Horizonte", "PA": "Belém",
    "PB": "João Pessoa", "PR": "Curitiba", "PE": "Recife", "PI": "Teresina",
    "RJ": "Rio de Janeiro", "RN": "Natal", "RS": "Porto Alegre", "RO": "Porto Velho",
    "RR": "Boa Vista", "SC": "Florianópolis", "SP": "São Paulo", "SE": "Aracaju", "TO": "Palmas",
}
PRIMEIRA_ONDA_UF = {"PA", "MG", "CE", "GO", "RN", "RS", "PE", "BA", "SP", "PI"}


def ler_snapshot() -> pd.DataFrame:
    caminho = RAW / "mds_gas_povo" / "municipios_em_implementacao_202603.xlsx"
    wb = load_workbook(caminho, read_only=True, data_only=True)
    ws = wb["Municípios"]
    rows = list(ws.iter_rows(min_row=14, values_only=True))
    wb.close()
    df = pd.DataFrame([(r[0], r[1], r[2], r[3]) for r in rows if r[1] is not None],
                      columns=["uf_nome", "codigo_ibge", "municipio_snapshot", "regiao_snapshot"])
    df["codigo_ibge"] = df["codigo_ibge"].astype(str).str.replace(r"\.0$", "", regex=True).str.zfill(7)
    df["sem_revenda_20260313"] = True
    df["referencia_snapshot_revenda"] = pd.Timestamp("2026-03-13 17:00:00")
    assert len(df) == 1_111
    assert df["codigo_ibge"].is_unique
    return df


def integrar(snapshot: pd.DataFrame) -> pd.DataFrame:
    painel = pd.read_parquet(PROC / "painel_municipio_mes.parquet")
    dim = pd.read_parquet(PROC / "dim_municipio.parquet")
    teste = snapshot.merge(dim[["codigo_ibge", "municipio"]], on="codigo_ibge", how="left", validate="one_to_one")
    assert teste["municipio"].notna().all(), "Há códigos do snapshot ausentes na dimensão IBGE."

    painel = painel.merge(snapshot[["codigo_ibge", "sem_revenda_20260313", "referencia_snapshot_revenda"]],
                          on="codigo_ibge", how="left", validate="many_to_one")
    painel["sem_revenda_20260313"] = painel["sem_revenda_20260313"].fillna(False)
    painel["capital"] = [CAPITAIS_UF.get(uf) == municipio for uf, municipio in zip(painel["uf"], painel["municipio"])]
    painel["piloto_onda_1_20251124"] = painel["capital"] & painel["uf"].isin(PRIMEIRA_ONDA_UF)
    painel["piloto_onda_2_20260126"] = painel["capital"] & ~painel["piloto_onda_1_20251124"]
    painel["data_concessao_administrativa_capitais"] = pd.NaT
    painel.loc[painel["piloto_onda_1_20251124"], "data_concessao_administrativa_capitais"] = pd.Timestamp("2025-11-24")
    painel.loc[painel["piloto_onda_2_20260126"], "data_concessao_administrativa_capitais"] = pd.Timestamp("2026-01-26")

    assert painel.loc[painel["competencia"].eq(painel["competencia"].min()), "capital"].sum() == 27
    assert painel.loc[painel["competencia"].eq(painel["competencia"].min()), "piloto_onda_1_20251124"].sum() == 10
    assert painel.loc[painel["competencia"].eq(painel["competencia"].min()), "sem_revenda_20260313"].sum() == 1_111
    return painel


def planilha_protocolo() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "Fontes"
    fontes = [
        ["Fonte", "Objeto", "Situação", "Data de referência", "URL", "Próxima ação"],
        ["MDS/SINAPSE", "Municípios sem revenda credenciada", "Obtida e validada", "13/03/2026 17h", URL_SNAPSHOT, "Usar como snapshot, não como histórico"],
        ["Vis Data 3", "Famílias beneficiárias, pessoas, vale emitido e valor disponibilizado", "Indicadores localizados; extração exige login/perfil", "A verificar", URL_VIS, "Solicitar exportação pública ou dados via LAI"],
        ["MDS", "Primeira onda em 10 capitais", "Cronologia oficial localizada", "24/11/2025", URL_INFORME1, "Usar como tratamento administrativo condicional"],
        ["MDS", "Segunda onda nas 17 capitais restantes", "Cronologia oficial localizada", "26/01/2026", URL_INFORME1, "Usar como grupo de comparação até a segunda onda"],
        ["MDS", "Expansão condicionada à revenda", "Regra oficial localizada", "23/03/2026", URL_INFORME2, "Não tratar como adoção exógena"],
    ]
    for row in fontes:
        ws.append(row)

    lai = wb.create_sheet("Campos_LAI")
    linhas_lai = [
        ["Bloco", "Campo solicitado", "Granularidade", "Período", "Justificativa analítica"],
        ["Exposição", "Data de habilitação operacional do programa", "Município", "01/11/2025 em diante", "Definir tratamento independentemente da retirada"],
        ["Elegibilidade", "Famílias elegíveis", "Município-mês", "11/2025 em diante", "Denominador da cobertura"],
        ["Seleção", "Famílias selecionadas", "Município-mês", "11/2025 em diante", "Separar elegibilidade de concessão"],
        ["Emissão", "Famílias com vale emitido e quantidade de vales emitidos", "Município-mês", "11/2025 em diante", "Mensurar oferta e intenção de tratar"],
        ["Utilização", "Vales utilizados", "Município-mês", "11/2025 em diante", "Numerador da taxa de utilização"],
        ["Não utilização", "Vales expirados, cancelados e não utilizados", "Município-mês", "11/2025 em diante", "Evitar seleção apenas entre retirantes"],
        ["Piloto", "Critérios formais para seleção das dez capitais da primeira onda", "Documento administrativo", "2025", "Avaliar ignorabilidade e DAG"],
        ["Revendas", "CNPJ pseudonimizado, município, data de credenciamento e descredenciamento", "Revenda-evento", "01/07/2025 em diante", "Reconstruir oferta pré e pós-tratamento"],
        ["Metadados", "Dicionário, competência contábil, regras de zero e revisões", "Documento", "Todas", "Garantir comparabilidade temporal"],
    ]
    for row in linhas_lai:
        lai.append(row)

    gates = wb.create_sheet("Gates")
    for row in [
        ["Gate", "Critério de aprovação", "Resultado atual"],
        ["Exposição", "Tratamento administrativo externo à retirada", "Parcial: disponível apenas para as duas ondas de capitais"],
        ["Suporte", "Sobreposição entre 10 capitais tratadas e 17 controles; SMD aceitáveis", "Pendente de estimação"],
        ["Desfecho", "Mesma definição no pré e pós, com novembro-janeiro observável", "Reprovado com a base atual; depende de emissões/resultado comum"],
        ["Inferência", "Método adequado a 10 tratados, placebos e inferência conservadora", "Pendente"],
    ]:
        gates.append(row)

    for sheet in wb.worksheets:
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions
        for cell in sheet[1]:
            cell.font = Font(name="Arial", bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="1F4E78")
            cell.alignment = Alignment(wrap_text=True, vertical="center")
        for row in sheet.iter_rows(min_row=2):
            for cell in row:
                cell.font = Font(name="Arial", size=10)
                cell.alignment = Alignment(wrap_text=True, vertical="top")
        for col in range(1, sheet.max_column + 1):
            width = min(55, max(12, max(len(str(sheet.cell(r, col).value or "")) for r in range(1, sheet.max_row + 1)) + 2))
            sheet.column_dimensions[get_column_letter(col)].width = width
        sheet.row_dimensions[1].height = 30
    wb.save(OUT / "protocolo_aquisicao_dados.xlsx")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    snapshot = ler_snapshot()
    snapshot.to_parquet(PROC / "municipios_sem_revenda_20260313.parquet", index=False)
    painel = integrar(snapshot)
    painel.to_parquet(PROC / "painel_identificacao.parquet", index=False)
    con = duckdb.connect(str(PROC / "gas_povo_analitico.duckdb"))
    con.execute("CREATE OR REPLACE TABLE painel_identificacao AS SELECT * FROM read_parquet(?)",
                [str(PROC / "painel_identificacao.parquet")])
    con.execute("CREATE OR REPLACE TABLE municipios_sem_revenda_20260313 AS SELECT * FROM read_parquet(?)",
                [str(PROC / "municipios_sem_revenda_20260313.parquet")])
    con.close()
    planilha_protocolo()
    print({"municipios_sem_revenda": len(snapshot), "linhas_painel": len(painel), "capitais": 27, "primeira_onda": 10})


if __name__ == "__main__":
    main()

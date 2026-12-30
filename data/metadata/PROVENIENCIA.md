# Proveniência das bases

Data de acesso: 25.12.2026. Os arquivos em `data/raw/` foram preservados no formato recebido. A integridade de cada arquivo está registrada em `sha256_manifest.csv`.

## 1. Gás do Povo — pagamentos por voucher

- Fonte: Controladoria-Geral da União, Portal da Transparência.
- Página: <https://portaldatransparencia.gov.br/download-de-dados/gas-do-povo>
- Padrão da distribuição: `https://dadosabertos-download.cgu.gov.br/PortalDaTransparencia/saida/gas-do-povo/{AAAAMM}_GasdoPovo.zip`
- Pasta local: `raw/gas_do_povo_cgu/`
- Competências obtidas: 202511 e 202601–202611.
- Competências testadas, mas indisponíveis: 202512 e 202612 (HTTP 403 em 25.12.2026).
- Validação: 12 ZIPs testados integralmente; cada um contém um CSV e nenhum apresentou erro de CRC.

Observação: a base contém pagamentos/retiradas observados. Ela não representa, por si só, todos os vales emitidos nem todos os elegíveis.

## 2. Auxílio Gás dos Brasileiros — município por competência

- Fonte: MDS/SAGICAD, Vis Data 3.
- Explorador: <https://visdata.mds.gov.br/vis/data3/data-explorer.php>
- Indicador: “Programa Auxílio Gás para Brasileiros”.
- Pasta local: `raw/mds_visdata/`.
- Arquivo: `auxilio_gas_municipio_202112_202512.csv`.
- Cobertura observada: 12/2021 a 12/2025.
- Granularidade: município × competência bimestral.
- Linhas: 139.251.
- Chaves município–competência distintas: 139.251; nenhuma duplicata detectada.
- Municípios/códigos distintos: 5.571.
- Campos: famílias beneficiárias, valor total, valor médio, pessoas beneficiárias, responsáveis familiares femininas e percentual correspondente.
- Codificação recebida: Windows-1252/Latin-1; não converter o arquivo bruto.

O JSON de metadados retornado pelo mecanismo de busca do Vis Data foi preservado junto ao CSV.

## 3. Cadastro Único — famílias cadastradas

- Fonte: MDS/SAGICAD, Vis Data 3.
- Indicador: “Famílias cadastradas no Cadastro Único — número total”.
- Arquivo: `raw/mds_visdata/cadunico_familias_municipio.csv`.
- Cobertura observada: 08/2012 a 12/2026.
- Granularidade: município × mês.
- Linhas: 957.961.
- Chaves município–competência distintas: 957.961; nenhuma duplicata detectada.
- Municípios/códigos distintos: 5.571.
- Codificação recebida: Windows-1252/Latin-1; não converter o arquivo bruto.

Esta base fornece o denominador para taxas municipais. O número total de famílias cadastradas não equivale automaticamente ao número de famílias elegíveis ao programa; essa distinção deve constar no artigo.

## 4. Cadastro territorial municipal

- Fonte: API de Localidades do IBGE.
- URL: <https://servicodados.ibge.gov.br/api/v1/localidades/municipios>
- Arquivo: `raw/ibge/municipios.json`.
- Registros: 5.571.

O arquivo fornece códigos IBGE de sete dígitos, UF, região e regiões geográficas. Os CSVs do Vis Data usam código municipal de seis dígitos; o join deve ser documentado e validado, incluindo mudanças territoriais.

## 5. População municipal

- Fonte: SIDRA/IBGE, tabela 6579, variável 9324.
- URL consultada: <https://apisidra.ibge.gov.br/values/t/6579/n6/all/v/9324/p/2021,2022,2023,2024,2025?formato=json>
- Arquivo: `raw/sidra/populacao_municipal_2021_2025_t6579_v9324.json`.
- Registros, incluindo cabeçalho SIDRA: 16.714.

Antes do uso, verificar quais anos efetivamente foram retornados e como o IBGE trata estimativas intercensitárias.

## 6. Produto Interno Bruto municipal

- Fonte: SIDRA/IBGE, tabela 5938, variável 37.
- URL consultada: <https://apisidra.ibge.gov.br/values/t/5938/n6/all/v/37/p/last%203?formato=json>
- Arquivo: `raw/sidra/pib_municipal_2021_2023_t5938_v37.json`.
- Registros, incluindo cabeçalho SIDRA: 16.711.
- Unidade informada pelo SIDRA: mil reais, a preços correntes.

O PIB per capita deverá ser calculado apenas após harmonizar população e ano. Valores monetários comparados no tempo exigem deflator explícito.

## Restrições já conhecidas

1. O tratamento municipal ainda precisa ser definido com base na implantação observada e, preferencialmente, em cronograma administrativo externo.
2. Primeira retirada observada pode não ser igual à data oficial de implantação.
3. Ausência de arquivo/competência não deve ser convertida automaticamente em zero.
4. A base da CGU condiciona a observação à retirada do vale.
5. O cadastro municipal atual contém 5.571 códigos; análises históricas precisam harmonizar alterações territoriais.
6. Dados do Cadastro Único representam cadastramento, não elegibilidade perfeita nem população total.

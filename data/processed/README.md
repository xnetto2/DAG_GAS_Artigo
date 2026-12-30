# Base analítica município–mês

Gerada por `scripts/construir_base_analitica.py` em 25/12/2026, sem alterar os
arquivos de `data/raw/`.

## Arquivos

- `painel_municipio_mes.parquet`: formato principal, 334.260 linhas e 36 colunas.
- `painel_municipio_mes.csv.gz`: cópia interoperável compactada.
- `gas_povo_analitico.duckdb`: banco com as tabelas `painel_municipio_mes` e
  `dim_municipio` e índice na chave município–competência.
- `dim_municipio.parquet`: dimensão territorial do IBGE.
- `mapa_siafi_ibge_audit.csv`: trilha da conciliação CGU/SIAFI → IBGE, incluindo
  nomes históricos e variantes ortográficas.

## Unidade e chave

Cada linha representa um município em uma competência mensal. A chave composta
é `codigo_ibge + competencia`. O painel cobre 5.571 municípios e 60 meses, de
dezembro de 2021 a novembro de 2026.

## Grupos de variáveis

- Identificação: `codigo_ibge`, `municipio`, `uf`, `regiao`, `competencia`.
- Denominador: `cadunico_familias`.
- Auxílio Gás: colunas com prefixo `aux_`.
- Gás do Povo: colunas com prefixo `gas_`.
- Contexto: `populacao`, `pib_mil_reais`, `pib_per_capita`.
- Disponibilidade: `fonte_aux_disponivel`, `fonte_gas_disponivel`.
- Adoção observacional: `primeira_retirada_competencia`,
  `tratado_primeira_retirada`, `tempo_evento_meses`.

## Regras de ausência e zero

- Competência sem publicação permanece nula; não é convertida em zero.
- Em competência publicada do Gás do Povo, município sem linha recebe zero nas
  contagens e somas. Médias permanecem nulas.
- `gas_retiradas_obs` distingue linha originalmente observada de zero completado.
- O Auxílio Gás é bimestral; meses intermediários permanecem nulos.

## Interpretação causal

`primeira_retirada_competencia` é uma proxy construída a partir da primeira
retirada observada, não uma data administrativa de implantação. Não deve ser
tratada automaticamente como exposição exógena.

O diagnóstico encontrou forte concentração da primeira retirada em fevereiro
de 2026 (5.501 municípios), apenas 68 municípios em outras coortes e dois sem
retirada observada. Portanto, a base serve para medir e auditar a implantação,
mas a viabilidade de um DiD escalonado permanece limitada e depende de uma data
administrativa externa ou de outro contraste causal.

As taxas com sufixo `_por_mil_cadunico` usam famílias cadastradas como
denominador. Cadastro não é sinônimo de elegibilidade.

## Validações principais

- 334.260 chaves únicas município–competência.
- 34.142.664 retiradas conciliadas.
- Nenhum registro agregado da CGU sem código IBGE.
- Totais não negativos.
- Conciliação MDS → IBGE integral pelo código territorial de seis dígitos.
- Conciliação CGU → IBGE auditável por UF, SIAFI e denominação municipal.


# Diagnóstico empírico da identificação causal no painel município–mês

## Adoção observada, coortes e controles

### Takeaway
A primeira retirada observada não produz um desenho escalonado utilizável: 5.501 dos 5.571 municípios (98,74%) entram em fevereiro de 2026, e as coortes restantes correspondem a capitais muito precoces ou a poucos municípios pequenos e tardios. Isso descreve a difusão dos registros, mas não identifica uma data administrativa de tratamento.

### Cited Findings
- O painel tem 5.571 municípios. As coortes de primeira retirada são: novembro/2025 = 10; janeiro/2026 = 17; fevereiro = 5.501; março = 6; maio = 30; junho = 1; julho = 1; setembro = 2; novembro = 1; nunca = 2. — [Auditoria reproduzível local](auditoria_painel.py); [painel analítico](../../data/processed/painel_municipio_mes.parquet)
- Os 10 municípios de novembro são Salvador, Fortaleza, Goiânia, Belo Horizonte, Belém, Recife, Teresina, Natal, Porto Alegre e São Paulo. Os 17 de janeiro são exatamente as demais capitais estaduais/DF; conjuntamente, as 27 entradas precoces cobrem as 27 UFs. — [Auditoria reproduzível local](auditoria_painel.py); [dimensão municipal](../../data/processed/dim_municipio.parquet)
- Os controles ainda não tratados caem de 5.561 em novembro para 5.544 em janeiro, 43 em fevereiro, 37 em março/abril, 7 em maio e somente 2 em novembro de 2026. — [Auditoria reproduzível local](auditoria_painel.py)
- As coortes tardias são espacialmente concentradas: 30 dos 30 municípios de maio pertencem a RS, SC ou SP; as entradas de junho a novembro pertencem somente a RS ou SC. Os dois municípios sem retirada são Ribeirãozinho do Maranhão/MA e Montauri/RS. — [Auditoria reproduzível local](auditoria_painel.py)
- Todas as 12 competências disponíveis do Gás do Povo têm linhas para os 5.571 municípios, mas a atividade oscila de maneira incompatível com uma leitura simples de “implantação”: 5.528 municípios positivos em fevereiro, 4.524 em março e apenas 418 em abril, voltando a 5.537 em maio. As retiradas agregadas variam de 7.118.158 em março para 152.518 em abril e 1.948.523 em maio. — [Auditoria reproduzível local](auditoria_painel.py)

### Inferences
- A sequência “10 capitais → 17 capitais → quase todos os municípios” é compatível com uma implantação administrativa em fases. Todavia, isso é uma inferência a partir do padrão geográfico, não uma data oficial confirmada.
- As entradas tardias podem refletir implantação, capacidade local, baixa frequência do evento ou ausência temporária de retirada. Como o tratamento foi construído a partir do próprio resultado observado (`primeira retirada`), não é possível distingui-las com os arquivos atuais.
- Usar `primeira_retirada_competencia` como tratamento e `retiradas`/cobertura como desfecho gera circularidade: a unidade torna-se tratada exatamente quando o desfecho passa de zero. O contraste estima mecanicamente o aparecimento de registros, não necessariamente o efeito causal de oferta do programa.
- Um DiD escalonado municipal baseado nessa variável não é defensável: a coorte de massa domina a amostra, os grupos de comparação desaparecem quase integralmente em fevereiro e a exposição não é medida externamente ao desfecho.

### Gaps
- Falta cronograma administrativo municipal de lançamento/habilitação, independente das retiradas.
- Falta saber se ausência de retirada significa programa indisponível, nenhuma família com vale disponível, nenhuma utilização ou atraso/publicação incompleta.
- Não há competência dezembro/2025 na fonte Gás; isso reduz a resolução entre as duas ondas de capitais.

## Covariáveis pré-tratamento, suporte comum e desfechos

### Takeaway
Há covariáveis históricas úteis no baseline de dezembro de 2025, mas não há suporte comum plausível para parear capitais precoces com a adoção de fevereiro. Além disso, Auxílio Gás e Gás do Povo não possuem competências sobrepostas nem desfechos diretamente equivalentes.

### Cited Findings
- Em dezembro/2025, Cadastro Único, Auxílio Gás e população estão completos para todas as coortes; PIB per capita está ausente para todos porque o último PIB disponível no painel é anterior. Em janeiro/2026, somente Cadastro Único está observado; Auxílio Gás, população e PIB estão ausentes. — [Auditoria reproduzível local](auditoria_painel.py)
- No baseline dezembro/2025, as 27 capitais precoces têm mediana de 185.610 famílias no Cadastro Único; a coorte de fevereiro tem 2.765. As medianas populacionais são 691.875/1.545.816 nas duas ondas de capitais e 11.392 na coorte de fevereiro. — [Auditoria reproduzível local](auditoria_painel.py)
- A faixa de famílias no Cadastro Único das capitais precoces contém apenas 81 dos 5.501 municípios da coorte de fevereiro; a faixa populacional contém somente 62. Portanto, no máximo 1,47% e 1,13% dos controles candidatos, respectivamente, têm suporte univariado nesses dois marcadores de porte. — [Auditoria reproduzível local](auditoria_painel.py)
- A cobertura histórica do Auxílio Gás é menos separada: 4.282 municípios de fevereiro caem na faixa observada nas capitais. Isso não elimina a quase separação por porte, urbanização e condição de capital. — [Auditoria reproduzível local](auditoria_painel.py)
- A fonte Auxílio Gás cobre 25 competências bimestrais, de dezembro/2021 a dezembro/2025; a fonte Gás do Povo cobre 12 competências, de novembro/2025 a novembro/2026. Não existe nenhuma competência em que ambas as fontes estejam marcadas como disponíveis. — [Auditoria reproduzível local](auditoria_painel.py)
- Os campos comparáveis apenas em sentido contábil amplo são contagem de famílias/retiradas e valor total ou normalizações pelo Cadastro Único. Já número de retiradas não equivale a famílias beneficiárias, e dias até retirada, revendas, validade e tamanho familiar médio não existem na série prévia. — [Dicionário do painel](../../data/processed/README.md); [painel analítico](../../data/processed/painel_municipio_mes.parquet)

### Inferences
- PSM, vizinho mais próximo ou IPW entre capitais precoces e municípios de fevereiro enfrentariam violação substantiva de positividade. Um modelo de propensão provavelmente aprenderia “capital/porte”, gerando escores extremos; restringir aos 62–81 municípios na interseção mudaria radicalmente a população-alvo e ainda não resolveria confundimento por seleção administrativa.
- Auxílio Gás pode ser usado como conjunto de covariáveis pré-tratamento (nível e trajetória histórica de cobertura/valor), não como um desfecho automaticamente contínuo com retiradas do Gás do Povo.
- `gas_retiradas_por_mil_cadunico` e `aux_familias_por_mil_cadunico` não formam a mesma variável: o numerador do primeiro é evento de retirada e o segundo é estoque/contagem de famílias beneficiárias. Qualquer junção em uma série deve ser rotulada como índice harmonizado aproximado e submetida a validação institucional, não tratada como desfecho idêntico.
- A alternância extrema de retiradas e municípios positivos sugere ciclos de validade/uso ou outra dinâmica de registro. Efeitos mensais devem controlar calendário do benefício; zero mensal não equivale automaticamente a ausência de cobertura.

### Gaps
- Faltam famílias elegíveis, vales emitidos e vales não retirados por município–mês, denominadores necessários para medir utilização real.
- Falta confirmar se o identificador familiar é estável entre competências para construir famílias únicas e evitar contar retiradas repetidas como cobertura.
- Faltam covariáveis municipais relevantes para seleção da implantação: rede prévia de revendas, capacidade administrativa, ruralidade, logística e conectividade.
- Falta documentação que estabeleça equivalência conceitual entre os indicadores históricos do Auxílio Gás e os registros de retirada do Gás do Povo.

## Desenhos sustentáveis e decisão de identificação

### Takeaway
Com os arquivos atuais, o produto defensável é uma análise descritiva rigorosa da implantação e utilização, não matched DiD causal. O desenho causal pode ser reaberto somente com data administrativa externa e um desfecho não usado para definir tratamento; alternativamente, é preciso mudar unidade, estimando ou fonte.

### Cited Findings
- Após a adoção em massa de fevereiro restam somente 43 municípios ainda não tratados; após maio restam 7. Esses controles são majoritariamente municípios muito pequenos e concentrados no Sul, enquanto os 27 precoces são todas capitais. — [Auditoria reproduzível local](auditoria_painel.py)
- O painel contém séries completas por município para as competências publicadas, permitindo sumarizar distribuição territorial, intensidade por Cadastro Único, revendas, valores e dias de retirada, sem atribuição causal. — [Dicionário do painel](../../data/processed/README.md); [painel analítico](../../data/processed/painel_municipio_mes.parquet)

### Inferences
- **Não recomendar:** DiD escalonado por primeira retirada; matched DiD capitais versus demais municípios; comparação tardios versus fevereiro; TWFE; synthetic control nacional; ou antes/depois que concatene automaticamente Auxílio Gás e Gás do Povo. Todos falham por circularidade, falta de suporte, ausência de doadores ou descontinuidade de mensuração.
- **Suportado agora, como descrição:** mapa e cronologia das primeiras retiradas; perfis das ondas; cobertura/intensidade por mil famílias cadastradas; persistência e periodicidade; heterogeneidade regional; concentração de revendas; e associações ajustadas entre características prévias e intensidade posterior. Coeficientes devem ser chamados de associações, não efeitos.
- **Causal condicional à obtenção de novos dados:** se houver datas oficiais municipais de habilitação e vales emitidos/não retirados, pode-se definir intenção de tratar e estimar adoção escalonada com municípios ainda não habilitados, verificando suporte e pré-tendências. A data oficial deve ser anterior e independente da utilização.
- **Alternativa quase-experimental em outra unidade:** o corte de tamanho familiar que determina validade de 2 versus 3 meses aponta para regressão descontínua local em famílias próximas ao limiar (3 versus 4 pessoas), não para PSM. Ainda assim, exige todos os vales emitidos, inclusive não retirados, e hipóteses de continuidade/manipulação; com apenas retirantes, o desfecho sofre seleção e truncamento.
- **Alternativa programática:** buscar variação administrativa externa — cronograma por município/revenda, sorteio ou fila de credenciamento, limiar de elegibilidade, expansão de rede ou choque logístico — e construir o DAG em torno dessa variação. Sem isso, a exigência acadêmica de “pareamento + DiD” não deve ser atendida apenas formalmente.

### Gaps
- Necessário obter e validar o cronograma oficial de implantação/credenciamento municipal ou por revenda.
- Necessário escolher um estimando explícito: efeito da disponibilidade sobre utilização, efeito sobre cobertura de elegíveis, efeito da validade sobre retirada, ou efeito sobre gasto das famílias. Cada um exige população e desfecho diferentes.
- Não há, nos arquivos atuais, medida de bem-estar, consumo de gás, insegurança energética ou gasto domiciliar; portanto, não se pode estimar impacto final da política.

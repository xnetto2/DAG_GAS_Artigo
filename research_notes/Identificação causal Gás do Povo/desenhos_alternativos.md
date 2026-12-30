# Desenhos causais alternativos para o Gás do Povo

## Que variação de tratamento existe e quais desenhos são defensáveis?

### Takeaway
Há uma variação administrativa real e documentada que não aparece quando se usa apenas a primeira retirada mensal: a modalidade de vale começou em 24/11/2025 em dez capitais, antes da expansão nacional. O desenho mais defensável para o artigo é, portanto, um DiD curto de implantação precoce, com as dez capitais tratadas e cidades comparáveis ainda não tratadas; ele estima o efeito da oferta antecipada do vale, não o efeito de longo prazo do programa. A validade depende de recuperar resultados mensais de novembro de 2025 a janeiro de 2026 e de mostrar suporte e tendências prévias.

### Cited Findings
- A primeira fase começou em 24/11/2025 em São Paulo, Salvador, Fortaleza, Recife, Belém, Belo Horizonte, Goiânia, Teresina, Natal e Porto Alegre, para cerca de um milhão de famílias; a meta anunciada era superar 15 milhões de famílias até março de 2026 — [MDS, notícia oficial da primeira fase](https://www.gov.br/mds/pt-br/noticias-e-conteudos/Noticias/2025/mds-investe-r-94-milhoes-na-primeira-fase-do-gas-do-povo-wellington-dias-participa-do-inicio-das-entregas-em-sao-paulo).
- A política alterou a forma de entrega, passando do pagamento em dinheiro para a recarga direta do botijão; logo, não é correto assumir continuidade perfeita do mecanismo antigo — [MDS, notícia oficial da primeira fase](https://www.gov.br/mds/pt-br/noticias-e-conteudos/Noticias/2025/mds-investe-r-94-milhoes-na-primeira-fase-do-gas-do-povo-wellington-dias-participa-do-inicio-das-entregas-em-sao-paulo).
- A modalidade de gratuidade foi criada pela MP nº 1.313/2025, regulamentada pelo Decreto nº 12.649/2025 e posteriormente convertida na Lei nº 15.348/2026 — [MME, regras e normativos](https://www.gov.br/mme/pt-br/gas-do-povo/regras-e-normativos/regras-e-normativos); [MP 1.313/2025](https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2025/Mpv/mpv1313.htm); [Decreto 12.649/2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/D12649.htm); [Lei 15.348/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15348.htm).
- O MDS informa seleção automatizada e mensal, condicionada à disponibilidade orçamentária, com prioridade atual para famílias do Bolsa Família e com duas ou mais pessoas; isso cria seleção administrativa, mas não uma loteria ou limiar público de pontuação que, por si só, permita RDD — [MDS, página do programa](https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo).
- O recebimento segue regra determinística de composição: famílias de duas ou três pessoas recebem um vale a cada três meses; famílias de quatro ou mais, a cada dois meses — [MDS, página do programa](https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo).
- Em adoção em momentos diferentes, comparações TWFE podem misturar unidades já tratadas como controles; estimadores por grupo e período foram desenvolvidos para efeitos heterogêneos — [Callaway e Sant'Anna (2021)](https://doi.org/10.1016/j.jeconom.2020.12.001); [Goodman-Bacon (2021)](https://doi.org/10.1016/j.jeconom.2021.03.014).

### Inferences
- **Recomendação principal:** estimar o ATT da implantação precoce do vale nas dez capitais entre 24/11/2025 e imediatamente antes da expansão nacional, contra capitais não escolhidas ou grandes municípios comparáveis. Unidade: município-mês. Tratamento: pertencimento à primeira fase. Desfecho primário: vales utilizados por 1.000 famílias com vale emitido; secundários: proporção emitido/utilizado, cobertura por 1.000 famílias do CadÚnico e número de revendas por 1.000 beneficiários.
- A melhor versão é um **matched DiD / controlled interrupted time series**: parear ou ponderar as dez capitais com municípios não iniciais usando somente covariáveis pré-24/11/2025 e depois estimar município e mês fixos, com inferência adequada ao pequeno número de tratados (wild cluster bootstrap ou randomization inference). O pré-período pode usar cobertura histórica do Auxílio Gás, mas o desfecho de utilização do vale só existe após a criação da modalidade; isso deve ser explicitado.
- Uma **triple difference** pode comparar (i) cidades da primeira fase versus outras, (ii) antes versus depois de 24/11/2025 e (iii) famílias prioritárias versus não prioritárias, mas somente com microdados de elegíveis/selecionados; sem esses dados, não é executável.
- A regra de frequência no corte de quatro pessoas sugere **regressão descontínua** para um estimando local sobre quantidade anual de vales/utilização, se famílias de três e quatro pessoas forem comparáveis e não houver outras regras no mesmo corte. Não permite PSM porque a propensão é 0/1 por construção e não resolve o requisito de DiD.
- Synthetic control é fraco aqui: há dez tratados simultâneos e uma janela pós-tratamento limpa muito curta. Pode ser robustez por capital, não desenho principal.
- Série temporal interrompida nacional sem grupo controle não separa o programa de choques coincidentes; fronteiras municipais também não ajudam, pois o programa é federal e o vale pode ser usado em revenda credenciada em qualquer município.
- Credenciamento de revendas é provavelmente capacidade/mediador e pode responder à própria implantação. Usá-lo como tratamento sem instrumento externo gera endogeneidade; datas de credenciamento são mais úteis para medir mecanismo e heterogeneidade.

### Gaps
- Não foi encontrada fonte oficial que diga que a escolha das dez capitais foi aleatória, nem regra pública de ordenação, pontuação ou loteria. A seleção deve ser tratada como não aleatória.
- É necessário confirmar a data exata da expansão para cada município e se as cidades ainda não contempladas continuaram recebendo a modalidade monetária no intervalo; a notícia informa a meta, não um cronograma municipal completo.
- A base CGU de retiradas não registra emissões não utilizadas. Sem a tabela Vis Data de vales emitidos, o efeito sobre utilização fica condicionado à retirada e não deve ser chamado de taxa de adesão.

## Quais dados oficiais tornam os desenhos executáveis?

### Takeaway
O MDS confirma que o Vis Data contém famílias beneficiárias, pessoas, mulheres responsáveis, famílias com vale emitido, valor disponibilizado e outros indicadores em recortes até município. Esses dados devem ser incorporados ao painel antes de estimar o matched DiD; o acesso municipal à lista de beneficiários existe via CECAD, mas é voltado às coordenações e não equivale a microdados públicos irrestritos.

### Cited Findings
- O Vis Data 3 oferece recortes Brasil–região–UF–regiões geográficas–município e inclui famílias beneficiárias, pessoas beneficiárias, mulheres responsáveis, famílias com vale emitido e valor disponibilizado — [MDS, dados consolidados](https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo/dados-consolidados-de-familias-beneficiarias-do-gas-do-povo).
- Coordenações municipais e estaduais podem acessar no CECAD a lista de famílias beneficiárias do Gás do Povo, apoiando gestão e acompanhamento — [MDS, lista de famílias/CECAD](https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo/lista-de-familias-beneficiarias-gas-do-povo).
- Elegibilidade exige CadÚnico atualizado nos últimos 24 meses e renda per capita de até meio salário mínimo; a seleção ainda elimina pendências de CPF, óbito do responsável e averiguação cadastral — [MDS, página do programa](https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo).
- O vale pode ser usado em revenda credenciada em qualquer município do território nacional, enfraquecendo a hipótese de não interferência entre municípios vizinhos — [MDS, página do programa](https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo).
- Os preços de referência são regionalizados, devendo entrar como controle contextual ou ser absorvidos por efeitos de UF-tempo quando o resultado for monetário — [MME, regras e normativos](https://www.gov.br/mme/pt-br/gas-do-povo/regras-e-normativos/regras-e-normativos); [Portaria Interministerial MME/MF nº 2/2026](https://www.in.gov.br/en/web/dou/-/portaria-interministerial-mme/mf-n-2-de-17-de-abril-de-2026-700468979).

### Inferences
- **Executável com dados já reunidos:** PSM/overlap weighting das cidades da primeira fase com controles, usando cobertura histórica do Auxílio Gás, CadÚnico, população, PIB per capita, região/UF e medidas prévias de capacidade. O DiD somente deve ser estimado depois de confirmar meses e desfechos comparáveis.
- **Executável com dados públicos adicionais:** extrair do Vis Data município-mês as famílias beneficiárias, vales emitidos e valores disponibilizados; combinar com retiradas CGU para construir `retiradas / vales_emitidos`. Obter também a lista/data histórica de revendas credenciadas, se a consulta oficial oferecer snapshot ou API.
- **Executável mediante solicitação administrativa/LAI:** datas de habilitação municipal; histórico de credenciamento por CNPJ e data; universo de famílias elegíveis, selecionadas e com vale emitido; emissão, uso, expiração/cancelamento por família; regra e documentos que determinaram as dez capitais. Microdados devem ser pseudonimizados e permanecer locais.
- **Não executável de modo defensável só com retiradas:** sobrevivência até uso, adesão, expiração e efeito sobre todas as famílias elegíveis, pois faltam os vales não utilizados e o universo em risco.
- Para resultados externos à operação, fontes candidatas são ANP (preços e revendas autorizadas), DATASUS/SIH (internações por queimaduras/doenças respiratórias, com defasagem e baixa frequência) e CadÚnico/PNAD (combustível de cocção quando disponível). Esses resultados exigem checagem específica de cobertura temporal e não devem ser prometidos sem auditoria.

### Gaps
- A página oficial do Vis Data descreve variáveis, mas não documenta ali uma API estável nem garante série histórica mensal exportável; será preciso inspecionar a aplicação e validar competências.
- Não foi localizada uma base pública aberta com data original de cada credenciamento de revenda; snapshots atuais não reconstituem a rede pré-tratamento.
- O acesso CECAD à lista familiar é direcionado a coordenações municipais/estaduais; não se deve presumir acesso público ou autorização para vinculação individual.

## Como integrar escore de propensão e DiD sem violar positividade e qual estimando usar?

### Takeaway
O escore deve modelar a chance de uma cidade entrar na primeira fase, nunca a validade 2/3 meses. Deve ser usado para construir comparabilidade antes do DiD, com diagnóstico explícito de suporte; com apenas dez tratados, overlap weighting ou matching com reposição e caliper é mais realista que pareamento rígido 1:1. O estimando recomendado é o ATT da oferta antecipada sobre a utilização dos vales emitidos no curto intervalo anterior à expansão.

### Cited Findings
- Métodos de escore de propensão são ferramentas de desenho para aproximar grupos comparáveis; balanceamento e sobreposição, não desempenho preditivo, são os diagnósticos centrais — [Stuart (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2943670/).
- Combinar matching e DiD pode reduzir viés quando a seleção depende de observáveis e diferenças invariantes no tempo, mas exige tendências paralelas condicionais e não corrige confundimento variável no tempo — [Ryan, Burgess e Dimick (2015)](https://doi.org/10.1001/jamasurg.2015.2151).
- Em DiD com tratamentos em tempos diferentes, o estimando precisa indicar grupo/coorte e período; estimadores de ATT por grupo-tempo evitam comparações contaminadas por unidades já tratadas — [Callaway e Sant'Anna (2021)](https://doi.org/10.1016/j.jeconom.2020.12.001).
- Métodos de controle sintético requerem pré-intervenção suficientemente informativo e doadores não afetados; são mais adequados como estudo de caso/robustez do que como substituto automático do DiD — [Abadie (2021)](https://doi.org/10.1257/jel.20191450).

### Inferences
- **Estimando:** `ATT_early = E[Y(implantação em 24/11/2025) - Y(sem implantação até a expansão nacional) | cidade na primeira fase]`, no período entre início e expansão. É um efeito de intenção de tratar/availability, não efeito de usar o vale nem efeito nacional de longo prazo.
- **População/unidade:** municípios; análise primária restrita a capitais pode maximizar comparabilidade institucional, mas deixa só 17 controles. Análise secundária inclui municípios grandes com overlap, desde que o balanço melhore e o estimando permaneça sobre as dez capitais tratadas.
- **Covariáveis prévias para o PS:** log população, famílias CadÚnico, cobertura e trajetória 2021–2025 do Auxílio Gás, PIB per capita, pobreza, urbanização, região/UF, capacidade municipal e rede de revendas medida antes do anúncio. Nunca incluir vales emitidos, retiradas ou revendas pós-implantação.
- **Procedimento:** estimar PS; plotar distribuições; descartar apenas regiões sem suporte conforme regra pré-especificada; usar overlap weights ou nearest-neighbor com reposição/caliper; relatar SMD e love plot; então estimar DiD ponderado/pareado com município e mês, tendências prévias e placebo de data. Relatar quais tratados saíram do suporte, pois isso redefine o ATT.
- Não há positividade para usar tamanho familiar como tratamento: a frequência é regra determinística. PSM que omita tamanho para fabricar overlap é inválido.
- Se não houver ao menos dois ou três períodos pós-24/11 antes da expansão, ou se não houver desfecho harmonizado nos controles, a combinação PSM+DiD não identifica o efeito. Nesse caso, o artigo deve apresentar a falha de identificação e usar o RDD no corte familiar como análise causal separada, deixando PSM/DiD como exercícios diagnósticos, não como evidência causal.
- Para um artigo de 8–15 páginas, o escopo mais viável é: DAG municipal; auditoria do rollout; propensity-score weighting; matched DiD da primeira fase; um estudo de eventos curto/placebos; robustez entre capitais versus grandes cidades; seção explícita de limitações e interferência.

### Gaps
- O tratamento tem apenas dez unidades e provavelmente foi escolhido por logística/capacidade não totalmente observada; mesmo excelente balanceamento não garante ausência de confundimento.
- A expansão quase simultânea limita o pós-período e o poder. Inferência assintótica clusterizada convencional pode ser inadequada; resultados devem ser apresentados com ICs conservadores e testes por permutação.
- Ainda é necessário auditar se dezembro de 2025 está disponível no Vis Data. A ausência desse mês reduziria drasticamente a janela causal.

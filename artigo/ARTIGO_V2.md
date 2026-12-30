# Ondas de implantação do Gás do Povo: alcance e desigualdade territorial na transição do Auxílio Gás

## Resumo

Como a desigualdade entre municípios pode cair enquanto a distância entre eles aumenta? A transição do Auxílio Gás para o Gás do Povo revela por que a escolha da métrica importa. Na comparação de quatro meses equivalentes de 2025 e 2026, a média nacional de famílias beneficiárias passou de 5,22 milhões para 14,81 milhões. O alcance cresceu em 99,57% dos municípios comparáveis. Nos três meses com dados do Cadastro Único em ambos os anos, a desigualdade relativa das taxas municipais de atendimento, medida pelo índice de Gini, caiu de 0,453 para 0,212. Já a distância entre dois pontos da distribuição, os percentis 90 e 10, aumentou de 29,46 para 31,24 pontos percentuais. Para investigar o que se pode atribuir à implantação antecipada nas capitais, o estudo recorreu à inferência causal. Para mapear possíveis causas comuns, utilizou um grafo acíclico direcionado (DAG). Para estimar a probabilidade de ingresso na primeira onda, calculou o escore de propensão. A busca por capitais semelhantes, por meio do pareamento por escore de propensão (PSM), preservou apenas dois pares. A comparação das mudanças entre as ondas, pelo método de diferenças-em-diferenças (DiD), apontou 157,6 retiradas a mais por mil famílias cadastradas nas capitais da primeira onda. Esse contraste mostra o início da operação, mas não comprova aumento do consumo doméstico de gás.

**Palavras-chave:** Gás do Povo; Auxílio Gás; desigualdade territorial; Cadastro Único; avaliação de políticas públicas.

## 1 Introdução

Entre fevereiro e outubro de 2025, o número de famílias beneficiárias do Auxílio Gás caiu de 5.428.179 para 5.019.842, retração de 7,52%. Poucos meses depois, o novo regime já registrava quase quinze milhões de famílias. A mudança suscita duas perguntas: em quantos municípios se observa essa expansão e em que medida ela aproximou os níveis locais de atendimento?

Uma expansão nacional pode resultar do crescimento de poucas metrópoles. Mesmo quando disseminada, pode beneficiar proporcionalmente mais os municípios de menor alcance inicial sem reduzir a diferença absoluta que os separa dos demais. Para distinguir essas situações, comparam-se os totais nacionais, as trajetórias municipais e a distribuição das taxas de alcance em relação ao Cadastro Único.

A passagem de uma transferência monetária para um vale vinculado à recarga modifica também o significado do registro. No primeiro regime, observa-se o contingente beneficiário da competência de pagamento. No segundo, uma família pode integrar o cadastro de beneficiárias sem receber novo vale naquele mês. O artigo distingue, por isso, o alcance administrativo da utilização e reserva à comparação das capitais uma pergunta mais restrita: o que as datas de concessão permitem inferir sobre a abertura operacional?

## 2 Contexto institucional e implantação do Gás do Povo

O Gás do Povo sucedeu o Programa Auxílio Gás dos Brasileiros, mas não representa mera continuidade nominal. A política anterior operava, predominantemente, por transferência monetária periódica; o novo arranjo passou a estruturar a concessão de vales destinados à retirada de botijões em revendas credenciadas. A mudança alcançou a unidade do benefício, a periodicidade, a infraestrutura de execução e o próprio significado dos indicadores administrativos. Por essa razão, séries do Auxílio Gás e do Gás do Povo não podem ser concatenadas como se medissem um desfecho invariável.

Documentos oficiais indicam que a primeira concessão ocorreu em 24 de novembro de 2025, em Belém, Belo Horizonte, Fortaleza, Goiânia, Natal, Porto Alegre, Recife, Salvador, São Paulo e Teresina. Em 26 de janeiro de 2026, a concessão alcançou as demais dezessete capitais. Em fevereiro, a migração de beneficiários do programa anterior promoveu expansão quase nacional; a etapa seguinte passou a depender também da existência de revenda credenciada no município (BRASIL, 2025; BRASIL, 2026).

Os registros municipais do VIS DATA corroboram essa cronologia. Há dez municípios com informação em novembro de 2025, 27 em janeiro de 2026, 5.569 em fevereiro, 5.570 em março e a totalidade dos 5.571 municípios a partir de maio. A Figura 1 evidencia que o processo não corresponde a uma adoção municipal gradual, distribuída por numerosas coortes, mas a poucas ondas de grande amplitude.

![Figura 1 — Municípios com registro no VIS DATA por competência](../outputs/figuras/ondas_implantacao_municipios.png)

**Figura 1 — Ondas administrativas de implantação do Gás do Povo.** Fonte: elaboração própria com dados do VIS DATA/MDS. Nota: dezembro de 2025 não consta da série disponibilizada; ausência de publicação não foi recodificada como zero.

Essa configuração restringe os desenhos possíveis. Fora das capitais, a quase simultaneidade da expansão elimina rapidamente o conjunto de municípios ainda não tratados. Nas capitais, subsiste um contraste administrativamente definido entre dez unidades antecipadas e dezessete unidades posteriores. É sobre esse contraste — limitado, porém observável — que recai a presente investigação.

## 3 Referencial teórico e trabalhos relacionados

### 3.1 Inferência causal orientada por DAG

Diagramas acíclicos direcionados constituem uma linguagem explícita para representar hipóteses causais, identificar caminhos de confundimento e distinguir variáveis anteriores ao tratamento de mediadores e colisores (GREENLAND; PEARL; ROBINS, 1999; PEARL, 2009; FACURE, [s. d.]). No caso estudado, a participação na primeira onda pode ter sido influenciada por porte populacional, capacidade administrativa, infraestrutura logística, cobertura preexistente do Auxílio Gás e condições socioeconômicas. Esses mesmos fatores são capazes de afetar a emissão e a retirada dos vales.

O DAG conceitual adotado pode ser sintetizado pelas seguintes relações:

```text
Porte, pobreza, capacidade administrativa e logística
              ├──────────────► seleção da primeira onda
              │                         │
              │                         ▼
              └──────────────► emissão de vales ───► retirada
                                           │               ▲
Rede de revendas prévia ───────────────────┴───────────────┘
Seleção/elegibilidade familiar ────────────► emissão e retirada
Implantação ─► expansão posterior da rede ─► retirada
```

A rede de revendas ilustra a importância da temporalidade. Se medida antes da política, pode atuar como causa comum da seleção e da utilização. Se expandida em resposta à implantação, torna-se mediadora e não deve integrar automaticamente o conjunto de ajuste. De modo semelhante, restringir a análise às famílias que retiraram o vale condicionaria a amostra a um evento afetado tanto pela oferta quanto pela necessidade familiar, com potencial viés de seleção por colisor (COLE et al., 2010).

### 3.2 Escore de propensão, suporte comum e balanceamento

O escore de propensão é a probabilidade condicional de tratamento dadas as covariáveis observadas. Sob intercambialidade condicional e positividade, seu uso pode tornar comparáveis as distribuições observadas dos grupos (ROSENBAUM; RUBIN, 1983). A estimação do escore, todavia, não substitui o diagnóstico do desenho. Poder preditivo elevado não constitui objetivo; importam a sobreposição das probabilidades e o balanceamento das covariáveis (AUSTIN, 2011; STUART, 2010).

Quando a sobreposição é limitada, o descarte de unidades altera a população à qual se refere o efeito estimado, e pesos extremos amplificam instabilidade e dependência de modelo (CRUMP et al., 2009). A ponderação por sobreposição atribui maior peso às unidades cuja condição de tratamento era menos determinística, concentrando a inferência na população de maior comparabilidade (LI; MORGAN; ZASLAVSKY, 2018). Ainda assim, nenhum procedimento estatístico cria contrafactuais onde os dados não contêm unidades substantivamente semelhantes. Ademais, o pareamento baseado apenas na proximidade do escore pode piorar o equilíbrio multivariado, razão pela qual o balanceamento deve ser diretamente verificado (KING; NIELSEN, 2019).

### 3.3 Diferenças-em-diferenças e adoção escalonada

O método de diferenças-em-diferenças compara a mudança temporal do grupo tratado à mudança observada em um grupo de comparação. Sua interpretação causal depende, entre outras condições, de que os resultados potenciais não tratados evoluíssem paralelamente na ausência da intervenção (CUNNINGHAM, 2021; HUNTINGTON-KLEIN, 2022). Em contextos de adoção escalonada, estimadores convencionais de efeitos fixos bidirecionais podem combinar comparações inadequadas entre unidades tratadas em momentos distintos e produzir ponderações de interpretação adversa (GOODMAN-BACON, 2021; CALLAWAY; SANT’ANNA, 2021; SUN; ABRAHAM, 2021).

A literatura recente também recomenda cautela com pré-testes de tendências paralelas. A ausência de significância estatística pode refletir baixa potência, sobretudo quando há poucas unidades tratadas, e não equivalência substantiva das trajetórias (ROTH, 2022; ROTH et al., 2023). Com somente dez capitais na primeira onda, a inferência convencional clusterizada permanece frágil e deveria, em análises confirmatórias, ser acompanhada de procedimentos próprios para poucos grupos tratados (CONLEY; TABER, 2011; FERMAN; PINTO, 2019).

## 4 Dados e construção da base analítica

### 4.1 Fontes e unidade de análise

A base analítica foi construída na unidade município–competência e reúne cinco conjuntos principais:

1. registros de retiradas e pagamentos do Portal da Transparência/CGU;
2. famílias beneficiárias, pessoas beneficiárias, vales emitidos e valores disponibilizados pelo VIS DATA/MDS;
3. histórico municipal do Auxílio Gás e do Cadastro Único;
4. população e produto interno bruto municipal do IBGE;
5. atos, informes e planilhas administrativas sobre as ondas de concessão e a disponibilidade de revendas.

O painel principal contém 334.260 observações, correspondentes a 5.571 municípios e 60 competências entre dezembro de 2021 e novembro de 2026. A extração municipal do VIS DATA acrescenta 61.314 registros distribuídos por 13 competências, de novembro de 2025 a dezembro de 2026. As somas municipais foram reconciliadas integralmente com os totais nacionais da plataforma. Ausências de publicação foram preservadas como valores nulos, em vez de convertidas arbitrariamente em zeros.

### 4.2 Comparação nacional e municipal

A base do Auxílio Gás contém 25 competências bimestrais de dezembro de 2021 a dezembro de 2025. Para evitar a sobreposição dos regimes, a linha de base termina em outubro de 2025. Comparam-se abril, junho, agosto e outubro de cada ano, após a fase de expansão nacional de fevereiro e março de 2026. As médias não representam famílias únicas acumuladas no período.

O índice de expansão relativa (IER) divide a média municipal de 2026 pela média de 2025. Exigem-se oito observações e média inicial positiva. São Felipe D’Oeste (RO) e Três Arroios (RS) apresentaram base zero; para Três Arroios também falta abril de 2026. Boa Esperança do Norte (MT) não tem registros nas quatro competências iniciais. Os totais nacionais incluem todos os registros disponíveis; as comparações territoriais mantêm os mesmos 5.568 municípios. A variação regional é a razão entre somas das médias, descontada a unidade, e não a média dos índices municipais.

Como o Cadastro Único não apresenta dados em abril de 2025 na extração utilizada, a taxa de alcance corresponde à média de junho, agosto e outubro, nos dois anos, das razões mensais entre famílias beneficiárias e cadastradas, multiplicadas por cem. Cada município tem o mesmo peso. A taxa não estima a fração de elegíveis atendidos: o cadastro inclui famílias que não satisfazem todos os critérios do programa.

### 4.3 Tratamento, grupos de comparação e desfechos

O tratamento é a participação na primeira onda administrativa de concessão, iniciada em 24 de novembro de 2025. O grupo tratado contém dez capitais; o grupo de comparação contém as dezessete capitais incorporadas em 26 de janeiro de 2026. O estimando ideal seria o efeito médio, entre as capitais antecipadas, da oferta precoce sobre a implantação operacional durante a janela anterior à segunda onda:

\[
ATT_{early}=E\left[Y_{it}(1)-Y_{it}(0)\mid Early_i=1\right].
\]

Os desfechos são: (a) famílias com vale emitido por mil famílias cadastradas no CadÚnico; e (b) retiradas por mil famílias cadastradas. Eles medem etapas operacionais distintas. Emissão representa concessão administrativa; retirada depende adicionalmente de informação, necessidade, acesso à revenda e decisão familiar. A razão entre retiradas e emissões na mesma competência não é uma taxa final de utilização, pois um vale pode ser retirado posteriormente.

### 4.4 Covariáveis pré-tratamento

O escore foi estimado com cinco covariáveis anteriores a 24 de novembro de 2025: logaritmo da população, famílias do CadÚnico por mil habitantes, cobertura média pregressa do Auxílio Gás, proporção de responsáveis familiares femininas e logaritmo do PIB per capita. A escolha foi orientada pelo DAG e pela disponibilidade uniforme para as 27 capitais. Não foram incluídas medidas posteriores da rede credenciada, por sua possível condição de mediador.

## 5 Estratégia empírica

### 5.1 Distribuição e trajetória histórica

O Gini e a razão entre os percentis 90 e 10 (P90/P10) medem dispersão relativa. A diferença P90 menos P10 mede distância em pontos percentuais. Uma distribuição pode apresentar queda na razão e aumento na diferença se a base crescer proporcionalmente mais, mas ganhar menos pontos. Recalculam-se as taxas com o cadastro de outubro de 2025 fixo e, em exercício separado, exclui-se alternadamente cada par de meses das contagens.

Uma regressão segmentada por mínimos quadrados descreve a série nacional em milhões de famílias. Incluem-se intercepto, tempo em bimestres centrado em abril de 2026, indicador do novo regime e interação entre ambos. Preserva-se a distância de calendário ao omitir a transição. Utilizam-se 24 pontos anteriores e quatro posteriores, com erros HAC de uma defasagem na sequência observada. Os intervalos são exploratórios: a série posterior é curta, a lacuna separa os segmentos e não existe controle nacional contemporâneo.

### 5.2 Análise complementar das capitais

### 5.2.1 Modelo de escore e ponderação

Estimou-se uma regressão logística regularizada para a probabilidade de uma capital integrar a primeira onda:

\[
e(X_i)=P(Early_i=1\mid X_i).
\]

Foram avaliados: intervalo de suporte comum, pareamento ótimo sem reposição no logit do escore, caliper de 0,2 desvio-padrão e ponderação por sobreposição. Para as tratadas, o peso de sobreposição é \(1-e(X_i)\); para os controles, \(e(X_i)\). O critério de balanceamento foi a diferença média padronizada absoluta, com referência de 0,10.

### 5.2.2 Diferenças-em-diferenças de curta duração

O exercício de DiD compara outubro e novembro de 2025:

\[
Y_{it}=\alpha+\beta Early_i+\gamma Post_t+
\delta(Early_i\times Post_t)+\varepsilon_{it}.
\]

O coeficiente \(\delta\) é estimado por mínimos quadrados ponderados, com pesos de sobreposição e erros-padrão agrupados no município. A especificação deve ser entendida como diagnóstico operacional. Em outubro, emissões e retiradas do novo programa são zeros estruturais; em novembro, somente as capitais antecipadas podem registrar valores positivos. Consequentemente, o contraste não observa uma trajetória prévia do mesmo desfecho.

### 5.2.3 Placebos e critérios de validade

Como verificação auxiliar, empregou-se a cobertura do Auxílio Gás para testar diferenças entre agosto e outubro de 2025 e inclinações diferenciais no período anterior. Trata-se de um placebo imperfeito, pois o programa precedente possuía desenho institucional distinto. Foram definidos três critérios para uma interpretação causal mais forte: suporte substantivo, balanceamento pós-ajuste e pré-períodos comparáveis do mesmo desfecho. A reprovação de qualquer critério limita o resultado à implantação operacional observada.

## 6 Resultados

### 6.1 A mudança de escala

A média nacional aumentou em 9,58 milhões de famílias por competência, de 5,22 milhões para 14,81 milhões (+183,5%). Em outubro, mesmo o menor total entre as quatro competências de 2026 (14.703.224) excedia em mais de nove milhões o maior de 2025 (5.374.619 em abril). A média de pessoas registradas passou de 16,12 milhões para 44,54 milhões. A expansão, portanto, também aparece quando se muda a unidade de contagem.

![Figura 2 — Série nacional](../outputs/figuras/v2_historico.png)

**Figura 2 — Famílias beneficiárias no Brasil, dezembro de 2021 a novembro de 2026.** Fonte: MDS/VIS DATA. Os pontos indicam competências publicadas; as linhas unem observações do mesmo programa. A faixa assinala a transição.

A regressão estima para abril de 2026 uma diferença de nível de 9,55 milhões em relação ao prolongamento linear da trajetória anterior (IC de 95% aproximado: 9,33 a 9,78 milhões). Iniciar a série em fevereiro de 2023 ou de 2024 eleva a diferença para 9,71 e 9,91 milhões. Já a mudança de inclinação varia de sinal conforme o início escolhido. O resultado estável é a diferença de nível entre registros administrativos, não uma aceleração persistente nem uma estimativa de famílias adicionais causadas pela reforma.

### 6.2 Extensão e persistência territorial

Em 5.544 municípios (99,57%) a média cresceu, em um permaneceu estável e em 23 diminuiu. Em 3.986 municípios a média ao menos duplicou e em 2.673 ao menos triplicou. As duas últimas categorias são cumulativas. Exigir crescimento em cada par de meses reduz o conjunto a 4.482 municípios (80,50%); oito apresentaram queda nas quatro comparações. Assim, a expansão média foi quase universal, mas sua regularidade mensal não foi.

Ao excluir um par de meses por vez, a quantidade de municípios com aumento variou de 5.524 a 5.553 e o crescimento agregado oscilou entre 180,53% e 186,31%. Nenhum mês isolado determina a conclusão.

![Figura 3 — Expansão regional](../outputs/figuras/v2_regioes.png)

**Figura 3 — Variação regional do número médio de famílias, 2025–2026.** Fonte: MDS/VIS DATA. Abril, junho, agosto e outubro; amostra comum.

O Centro-Oeste registrou o maior crescimento percentual (301,72%), à frente do Norte (297,09%), Sul (186,82%), Nordeste (176,68%) e Sudeste (144,79%). Em números absolutos, contudo, o Nordeste acrescentou 4,36 milhões de famílias à média, contra cerca de 605 mil no Centro-Oeste. A base inicial nordestina era mais de doze vezes maior. O ranking percentual não identifica, portanto, onde se concentrou a maior parcela do incremento nacional.

### 6.3 Convergência relativa e distância absoluta

A média simples das taxas municipais passou de 13,40 para 32,96 famílias por cem cadastradas. O coeficiente de variação caiu de 0,854 para 0,372, o Gini de 0,453 para 0,212 e a razão P90/P10 de 13,40 para 2,72. Com denominador fixo em outubro de 2025, o Gini passou de 0,452 para 0,209. A mudança na composição numérica do cadastro municipal não explica sozinha a queda da dispersão relativa.

![Figura 4 — Percentis das taxas municipais](../outputs/figuras/v2_dispersao.png)

**Figura 4 — Distância entre percentis das taxas municipais.** Fonte: MDS/VIS DATA e Cadastro Único. Médias de junho, agosto e outubro; municípios com peso igual.

O décimo percentil avançou de 2,38 para 18,14 e o nonagésimo de 31,84 para 49,39. O primeiro cresceu mais em termos proporcionais, mas o segundo ganhou mais pontos. A distância aumentou de 29,46 para 31,24 pontos percentuais e, com cadastro fixo, de 29,51 para 31,98. Os percentis descrevem posições na distribuição, não necessariamente os mesmos municípios em ambos os anos.

### 6.4 Capitais: suporte comum

A distribuição dos escores revela separação considerável entre as ondas. Das dez capitais antecipadas, apenas seis situam-se no intervalo de suporte comum; entre as dezessete capitais posteriores, oito permanecem nesse intervalo. A Figura 5 mostra que a participação precoce não se assemelha a uma designação quase aleatória entre capitais observacionalmente equivalentes.

![Figura 5 — Distribuição dos escores de propensão](../outputs/figuras/pscore_capitais.png)

**Figura 5 — Distribuição do escore de propensão e suporte comum.** Fonte: elaboração própria. Nota: o escore modela a participação nas dez capitais da primeira onda com covariáveis pré-tratamento.

Com caliper de 0,2 desvio-padrão do logit, somente dois pares foram conservados: Porto Alegre–Curitiba e Goiânia–Brasília. A contração da amostra não seria, por si só, impeditiva, mas os pares remanescentes apresentaram desequilíbrio elevado. A amostra pareada tampouco representa o conjunto das dez capitais tratadas, modificando substancialmente o estimando.

### 6.5 Balanceamento

O maior valor absoluto da diferença média padronizada foi 1,01 antes do ajuste. A ponderação por sobreposição o reduziu para 0,30, enquanto o pareamento o elevou para 2,74. Como se observa na Figura 6, nenhuma estratégia alcançou o patamar de 0,10 em todas as covariáveis.

![Figura 6 — Love plot do balanceamento](../outputs/figuras/love_plot_capitais.png)

**Figura 6 — Balanceamento das covariáveis antes e depois do ajuste.** Fonte: elaboração própria. Nota: a linha tracejada indica \(|SMD|=0{,}10\); valores inferiores representam melhor balanceamento.

O resultado é metodologicamente eloquente. O pareamento não apenas desperdiçou a maior parte da informação, como agravou a comparabilidade multivariada. A ponderação por sobreposição mostrou desempenho superior, mas insuficiente para reivindicar intercambialidade condicional. Assim, as estimativas ponderadas referem-se, quando muito, a uma população de capitais marginalmente comparáveis e permanecem vulneráveis a confundimento residual.

### 6.6 DiD operacional

O DiD ponderado estimou aumento de 222,0 vales emitidos por mil famílias do CadÚnico, com intervalo de confiança de 95% entre 175,1 e 268,8. Para retiradas, a estimativa foi de 157,6 por mil, com intervalo entre 113,6 e 201,7. A Figura 7 evidencia, contudo, a natureza peculiar do contraste: ambos os grupos partem de zero estrutural, e somente o grupo administrativamente habilitado pode apresentar resultado positivo em novembro.

![Figura 7 — Contraste operacional entre outubro e novembro](../outputs/figuras/did_operacional_capitais.png)

**Figura 7 — Médias ponderadas de emissões e retiradas nas capitais.** Fonte: elaboração própria. Nota: médias obtidas por ponderação de sobreposição; o pré-período contém zeros estruturais porque o novo programa ainda não operava.

O placebo com a cobertura do Auxílio Gás entre agosto e outubro de 2025 produziu estimativa de −0,71 e valor de \(p=0{,}653\). A inclinação diferencial anterior foi de −0,09 por bimestre, com \(p=0{,}930\). Esses resultados não indicam divergência anterior detectável, mas não confirmam tendências paralelas: a amostra é diminuta, o poder estatístico é reduzido e o desfecho pertence a uma política distinta.

## 7 Discussão

A distinção entre ritmo de crescimento e nível de atendimento altera a leitura regional. Embora o Centro-Oeste lidere a expansão percentual, a média municipal em 2026 foi de 24,38 beneficiárias por cem cadastradas, contra 44,88 no Nordeste. O Norte, com crescimento percentual próximo ao centro-oestino, alcançou 41,81. Uma estratégia de monitoramento orientada apenas pelo crescimento percentual ocultaria diferenças relevantes de alcance remanescente.

O calendário de emissão introduz outra distinção. Entre abril e outubro de 2026, o estoque nacional registrado variou de 14,80 para 14,70 milhões de famílias, enquanto o número de famílias com emissão passou de 206.018 para 9.368.993. Nos mesmos meses, os registros de retirada somaram 152.518 e 5.903.985, respectivamente. Uma retirada pode corresponder a emissão anterior. Dividir esses fluxos no mesmo mês não mede utilização nem permite classificar o saldo como desperdício.

O histórico do Auxílio Gás permite quantificar a escala anterior, mas não informa quantos botijões as famílias compravam com a transferência. O contraste entre capitais descreve a abertura do canal de entrega. Nenhuma das duas estratégias observa diretamente o consumo domiciliar.

## 8 Limitações e ameaças à validade

Primeiro, a regra de escolha das dez capitais iniciais não foi integralmente documentada. Covariáveis não observadas, como preparação logística, acordos administrativos ou disponibilidade prévia de revendas, podem ter determinado simultaneamente a seleção e a capacidade de gerar emissões e retiradas.

Segundo, há apenas dez unidades tratadas, o que limita a precisão e a validade de aproximações assintóticas. Os intervalos apresentados devem ser lidos como diagnósticos, não como garantia de inferência exata. Uma versão confirmatória deveria empregar testes de permutação ou procedimentos adequados a poucos grupos tratados.

Terceiro, o programa anterior não fornece um pré-desfecho perfeitamente comparável. Transferência monetária e vale para retirada de botijão são mecanismos diferentes. O placebo histórico informa sobre trajetórias de cobertura social, mas não identifica a tendência contrafactual das retiradas.

Quarto, os registros da CGU contemplam retiradas observadas, não o universo completo de vales emitidos, expirados, cancelados ou não utilizados. A incorporação do VIS DATA melhora o denominador administrativo, mas não permite acompanhar coortes individuais de emissão até o desfecho final.

Quinto, pode haver interferência entre municípios. Famílias podem utilizar redes de revendas situadas fora do município de residência, e expansão de estoque ou credenciamento em uma localidade pode afetar localidades vizinhas, violando versões estritas da hipótese de não interferência (HUDGENS; HALLORAN, 2008).

## 9 Conclusão

A expansão administrativa não se restringiu às capitais ou a poucos municípios populosos. A média aumentou em 99,57% dos municípios comparáveis, e quatro em cada cinco apresentaram crescimento nos quatro pares de meses. A maior contribuição absoluta veio do Nordeste, enquanto o crescimento proporcional mais intenso ocorreu no Centro-Oeste.

A resposta sobre desigualdade depende da medida escolhida. A razão entre os percentis extremos examinados caiu de 13,40 para 2,72, mas a distância entre eles aumentou 1,78 ponto percentual. O resultado persistiu com cadastro fixo. Para o monitoramento da política, recomenda-se publicar conjuntamente nível de atendimento, dispersão relativa e diferença absoluta, evitando que a melhora de uma medida seja tomada como evidência de melhora em todas.

O próximo indicador necessário é a proporção de vales de cada coorte de emissão resgatados até o vencimento, por município de residência e disponibilidade de revendas. Ele permitiria localizar barreiras entre concessão e retirada que a expansão do cadastro, por si só, não revela.

## Declaração de uso de inteligência artificial

Ferramentas de inteligência artificial generativa foram utilizadas como apoio à organização da estrutura textual, à revisão linguística e à elaboração de código para processamento e visualização dos dados. A definição da pergunta de pesquisa, as decisões metodológicas, a validação das bases, a interpretação dos resultados e a responsabilidade pelo conteúdo permanecem sob supervisão do autor. 

## Referências

ABADIE, Alberto. Semiparametric difference-in-differences estimators. *The Review of Economic Studies*, v. 72, n. 1, p. 1–19, 2005. DOI: <https://doi.org/10.1111/0034-6527.00321>.

AUSTIN, Peter C. An introduction to propensity score methods for reducing the effects of confounding in observational studies. *Multivariate Behavioral Research*, v. 46, n. 3, p. 399–424, 2011. DOI: <https://doi.org/10.1080/00273171.2011.568786>.

BRASIL. Presidência da República. Casa Civil. *Avaliação de políticas públicas: guia prático de análise ex post*. Brasília, DF: Casa Civil, 2018. v. 2.

BRASIL. Ministério do Desenvolvimento e Assistência Social, Família e Combate à Fome. *Informe Gás do Povo nº 01*. Brasília, DF: MDS, 2025. Disponível em: <https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo/informes/informe-gas-do-povo-no01>. Acesso em: 25 dez. 2026.

BRASIL. Ministério do Desenvolvimento e Assistência Social, Família e Combate à Fome. *Informe Gás do Povo nº 02*. Brasília, DF: MDS, 2026. Disponível em: <https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo/informes/informe-gas-do-povo-no02>. Acesso em: 25 dez. 2026.

CALLAWAY, Brantly; SANT’ANNA, Pedro H. C. Difference-in-differences with multiple time periods. *Journal of Econometrics*, v. 225, n. 2, p. 200–230, 2021. DOI: <https://doi.org/10.1016/j.jeconom.2020.12.001>.

COLE, Stephen R. et al. Illustrating bias due to conditioning on a collider. *International Journal of Epidemiology*, v. 39, n. 2, p. 417–420, 2010. DOI: <https://doi.org/10.1093/ije/dyp334>.

CONLEY, Timothy G.; TABER, Christopher R. Inference with “difference in differences” with a small number of policy changes. *The Review of Economics and Statistics*, v. 93, n. 1, p. 113–125, 2011.

CRUMP, Richard K. et al. Dealing with limited overlap in estimation of average treatment effects. *Biometrika*, v. 96, n. 1, p. 187–199, 2009.

CUNNINGHAM, Scott. *Causal inference: the mixtape*. New Haven: Yale University Press, 2021.

FACURE, Matheus. *Causal inference for the brave and true*. [S. l.], [s. d.]. Disponível em: <https://matheusfacure.github.io/python-causality-handbook/landing-page.html>. Acesso em: 25 dez. 2026.

FERMAN, Bruno; PINTO, Cristine. Inference in differences-in-differences with few treated groups and heteroskedasticity. *The Review of Economics and Statistics*, v. 101, n. 3, p. 452–467, 2019.

GERTLER, Paul J. et al. *Avaliação de impacto na prática*. 2. ed. Washington, DC: Banco Interamericano de Desenvolvimento; Banco Mundial, 2018.

GOODMAN-BACON, Andrew. Difference-in-differences with variation in treatment timing. *Journal of Econometrics*, v. 225, n. 2, p. 254–277, 2021.

GREENLAND, Sander; PEARL, Judea; ROBINS, James M. Causal diagrams for epidemiologic research. *Epidemiology*, v. 10, n. 1, p. 37–48, 1999.

HUDGENS, Michael G.; HALLORAN, M. Elizabeth. Toward causal inference with interference. *Journal of the American Statistical Association*, v. 103, n. 482, p. 832–842, 2008.

HUNTINGTON-KLEIN, Nick. *The effect: an introduction to research design and causality*. Boca Raton: CRC Press, 2022.

KING, Gary; NIELSEN, Richard. Why propensity scores should not be used for matching. *Political Analysis*, v. 27, n. 4, p. 435–454, 2019.

LI, Fan; MORGAN, Kari Lock; ZASLAVSKY, Alan M. Balancing covariates via propensity score weighting. *Journal of the American Statistical Association*, v. 113, n. 521, p. 390–400, 2018.

PEARL, Judea. *Causality: models, reasoning, and inference*. 2. ed. Cambridge: Cambridge University Press, 2009.

ROSENBAUM, Paul R.; RUBIN, Donald B. The central role of the propensity score in observational studies for causal effects. *Biometrika*, v. 70, n. 1, p. 41–55, 1983.

ROTH, Jonathan. Pretest with caution: event-study estimates after testing for parallel trends. *American Economic Review: Insights*, v. 4, n. 3, p. 305–322, 2022.

ROTH, Jonathan et al. What’s trending in difference-in-differences? A synthesis of the recent econometrics literature. *Journal of Econometrics*, v. 235, n. 2, p. 2218–2244, 2023.

STUART, Elizabeth A. Matching methods for causal inference: a review and a look forward. *Statistical Science*, v. 25, n. 1, p. 1–21, 2010.

SUN, Liyang; ABRAHAM, Sarah. Estimating dynamic treatment effects in event studies with heterogeneous treatment effects. *Journal of Econometrics*, v. 225, n. 2, p. 175–199, 2021.

> A base bibliográfica ampliada e comentada está disponível em [`REFERENCIAS.md`](../REFERENCIAS.md).

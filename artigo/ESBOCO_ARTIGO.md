# Ondas de implantação do Gás do Povo: uma análise com DAG, escore de propensão e diferenças-em-diferenças

**Minuta inicial — versão de trabalho**

## Resumo

Este artigo examina as possibilidades e os limites da identificação causal na implantação do Programa Gás do Povo. A estratégia empírica explora duas ondas administrativas: a concessão antecipada em dez capitais, iniciada em novembro de 2025, e a incorporação das demais dezessete capitais em janeiro de 2026. Construiu-se um painel municipal mensal que integra registros do VIS DATA, do Portal da Transparência, do Cadastro Único, do antigo Auxílio Gás, do Instituto Brasileiro de Geografia e Estatística e de documentos administrativos do Ministério do Desenvolvimento e Assistência Social, Família e Combate à Fome. Um diagrama causal orientou a seleção de covariáveis anteriores ao tratamento. Estimou-se, então, o escore de propensão à participação na primeira onda e avaliaram-se suporte comum, balanceamento e viabilidade de uma especificação de diferenças-em-diferenças. Os diagnósticos revelam sobreposição limitada: apenas seis das dez capitais antecipadas pertencem ao suporte comum e o pareamento por caliper conserva somente dois pares. Embora o DiD ponderado registre aumento imediato de emissões e retiradas, o contraste captura primordialmente a abertura administrativa do programa, sem pré-tendências observáveis do mesmo desfecho. Conclui-se que o desenho é informativo para avaliar a implantação operacional, mas insuficiente para sustentar, isoladamente, uma interpretação causal substantiva.

**Palavras-chave:** inferência causal; políticas públicas; Gás do Povo; escore de propensão; diferenças-em-diferenças; DAG.

## 1 Introdução

A avaliação de políticas públicas não se exaure na constatação de que determinada intervenção foi executada, alcançou certo contingente populacional ou mobilizou recursos orçamentários. Seu propósito analítico mais exigente consiste em discernir o que teria ocorrido às unidades beneficiárias na ausência da política, isto é, em construir um contrafactual empiricamente plausível. Tal exigência distingue o monitoramento administrativo da avaliação de impacto e impede que a mera sucessão temporal entre intervenção e resultado seja convertida, sem mediações, em causalidade (GERTLER et al., 2018; BRASIL, 2018).

O Programa Gás do Povo oferece um caso particularmente instrutivo. A política foi implementada por etapas, inicialmente em dez capitais, posteriormente nas demais capitais e, em seguida, em quase todo o território nacional. À primeira vista, essa cronologia parece fornecer a variação temporal e geográfica necessária a um desenho de diferenças-em-diferenças. A aparência, contudo, é enganosa: a seleção das primeiras capitais não foi aleatória; a janela exclusiva de exposição foi curta; os desfechos específicos do novo programa inexistiam antes de sua criação; e a transição do antigo Auxílio Gás envolveu transformação substancial do mecanismo de entrega do benefício.

O problema de pesquisa pode, portanto, ser formulado nos seguintes termos: **em que medida as ondas administrativas de implantação do Gás do Povo permitem estimar, mediante escore de propensão e diferenças-em-diferenças, o efeito da concessão antecipada sobre a implementação operacional do programa nas capitais brasileiras?** A pergunta é intencionalmente circunscrita. Não se pretende inferir, com os dados disponíveis, efeitos sobre segurança alimentar, pobreza energética ou bem-estar familiar. O objeto imediato é a oferta antecipada e sua manifestação nos registros de emissão e retirada de vales.

A hipótese de trabalho é dupla. Primeiro, espera-se que a abertura administrativa produza incremento mecânico e imediato de emissões e retiradas nas capitais antecipadas. Segundo, conjectura-se que a composição não aleatória das ondas e a exiguidade da janela temporal comprometam a interpretação desse incremento como efeito causal generalizável. O artigo, assim, não utiliza métodos quase-experimentais como ornamento formal; emprega-os como instrumentos de auditoria da própria identificação.

As contribuições são três. A primeira é substantiva: reconstrói-se, com granularidade municipal e mensal, a implantação do Gás do Povo. A segunda é metodológica: um DAG explicita as relações entre seleção administrativa, capacidade estatal, condições socioeconômicas, infraestrutura comercial, emissão e retirada. A terceira é epistemológica: demonstra-se que a reprovação dos pressupostos de um desenho causal constitui resultado científico relevante, preferível à produção de uma estimativa precisa para um contrafactual implausível.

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

### 4.2 Tratamento, grupos de comparação e desfechos

O tratamento é a participação na primeira onda administrativa de concessão, iniciada em 24 de novembro de 2025. O grupo tratado contém dez capitais; o grupo de comparação contém as dezessete capitais incorporadas em 26 de janeiro de 2026. O estimando ideal seria o efeito médio, entre as capitais antecipadas, da oferta precoce sobre a implantação operacional durante a janela anterior à segunda onda:

\[
ATT_{early}=E\left[Y_{it}(1)-Y_{it}(0)\mid Early_i=1\right].
\]

Os desfechos são: (a) famílias com vale emitido por mil famílias cadastradas no CadÚnico; e (b) retiradas por mil famílias cadastradas. Eles medem etapas operacionais distintas. Emissão representa concessão administrativa; retirada depende adicionalmente de informação, necessidade, acesso à revenda e decisão familiar. A razão entre retiradas e emissões na mesma competência não é uma taxa final de utilização, pois um vale pode ser retirado posteriormente.

### 4.3 Covariáveis pré-tratamento

O escore foi estimado com cinco covariáveis anteriores a 24 de novembro de 2025: logaritmo da população, famílias do CadÚnico por mil habitantes, cobertura média pregressa do Auxílio Gás, proporção de responsáveis familiares femininas e logaritmo do PIB per capita. A escolha foi orientada pelo DAG e pela disponibilidade uniforme para as 27 capitais. Não foram incluídas medidas posteriores da rede credenciada, por sua possível condição de mediador.

## 5 Estratégia empírica

### 5.1 Modelo de escore e ponderação

Estimou-se uma regressão logística regularizada para a probabilidade de uma capital integrar a primeira onda:

\[
e(X_i)=P(Early_i=1\mid X_i).
\]

Foram avaliados: intervalo de suporte comum, pareamento ótimo sem reposição no logit do escore, caliper de 0,2 desvio-padrão e ponderação por sobreposição. Para as tratadas, o peso de sobreposição é \(1-e(X_i)\); para os controles, \(e(X_i)\). O critério de balanceamento foi a diferença média padronizada absoluta, com referência de 0,10.

### 5.2 Diferenças-em-diferenças de curta duração

O exercício de DiD compara outubro e novembro de 2025:

\[
Y_{it}=\alpha+\beta Early_i+\gamma Post_t+
\delta(Early_i\times Post_t)+\varepsilon_{it}.
\]

O coeficiente \(\delta\) é estimado por mínimos quadrados ponderados, com pesos de sobreposição e erros-padrão agrupados no município. A especificação deve ser entendida como diagnóstico operacional. Em outubro, emissões e retiradas do novo programa são zeros estruturais; em novembro, somente as capitais antecipadas podem registrar valores positivos. Consequentemente, o contraste não observa uma trajetória prévia do mesmo desfecho.

### 5.3 Placebos e critérios de validade

Como verificação auxiliar, empregou-se a cobertura do Auxílio Gás para testar diferenças entre agosto e outubro de 2025 e inclinações diferenciais no período anterior. Trata-se de um placebo imperfeito, pois o programa precedente possuía desenho institucional distinto. Foram definidos três critérios para uma interpretação causal mais forte: suporte substantivo, balanceamento pós-ajuste e pré-períodos comparáveis do mesmo desfecho. A reprovação de qualquer critério limita o resultado à implantação operacional observada.

## 6 Resultados

### 6.1 Suporte comum

A distribuição dos escores revela separação considerável entre as ondas. Das dez capitais antecipadas, apenas seis situam-se no intervalo de suporte comum; entre as dezessete capitais posteriores, oito permanecem nesse intervalo. A Figura 2 mostra que a participação precoce não se assemelha a uma designação quase aleatória entre capitais observacionalmente equivalentes.

![Figura 2 — Distribuição dos escores de propensão](../outputs/figuras/pscore_capitais.png)

**Figura 2 — Distribuição do escore de propensão e suporte comum.** Fonte: elaboração própria. Nota: o escore modela a participação nas dez capitais da primeira onda com covariáveis pré-tratamento.

Com caliper de 0,2 desvio-padrão do logit, somente dois pares foram conservados: Porto Alegre–Curitiba e Goiânia–Brasília. A contração da amostra não seria, por si só, impeditiva, mas os pares remanescentes apresentaram desequilíbrio elevado. A amostra pareada tampouco representa o conjunto das dez capitais tratadas, modificando substancialmente o estimando.

### 6.2 Balanceamento

O maior valor absoluto da diferença média padronizada foi 1,01 antes do ajuste. A ponderação por sobreposição o reduziu para 0,30, enquanto o pareamento o elevou para 2,74. Como se observa na Figura 3, nenhuma estratégia alcançou o patamar de 0,10 em todas as covariáveis.

![Figura 3 — Love plot do balanceamento](../outputs/figuras/love_plot_capitais.png)

**Figura 3 — Balanceamento das covariáveis antes e depois do ajuste.** Fonte: elaboração própria. Nota: a linha tracejada indica \(|SMD|=0{,}10\); valores inferiores representam melhor balanceamento.

O resultado é metodologicamente eloquente. O pareamento não apenas desperdiçou a maior parte da informação, como agravou a comparabilidade multivariada. A ponderação por sobreposição mostrou desempenho superior, mas insuficiente para reivindicar intercambialidade condicional. Assim, as estimativas ponderadas referem-se, quando muito, a uma população de capitais marginalmente comparáveis e permanecem vulneráveis a confundimento residual.

### 6.3 DiD operacional

O DiD ponderado estimou aumento de 222,0 vales emitidos por mil famílias do CadÚnico, com intervalo de confiança de 95% entre 175,1 e 268,8. Para retiradas, a estimativa foi de 157,6 por mil, com intervalo entre 113,6 e 201,7. A Figura 4 evidencia, contudo, a natureza peculiar do contraste: ambos os grupos partem de zero estrutural, e somente o grupo administrativamente habilitado pode apresentar resultado positivo em novembro.

![Figura 4 — Contraste operacional entre outubro e novembro](../outputs/figuras/did_operacional_capitais.png)

**Figura 4 — Médias ponderadas de emissões e retiradas nas capitais.** Fonte: elaboração própria. Nota: médias obtidas por ponderação de sobreposição; o pré-período contém zeros estruturais porque o novo programa ainda não operava.

O placebo com a cobertura do Auxílio Gás entre agosto e outubro de 2025 produziu estimativa de −0,71 e valor de \(p=0{,}653\). A inclinação diferencial anterior foi de −0,09 por bimestre, com \(p=0{,}930\). Esses resultados não indicam divergência anterior detectável, mas não confirmam tendências paralelas: a amostra é diminuta, o poder estatístico é reduzido e o desfecho pertence a uma política distinta.

## 7 Discussão

Os resultados sustentam duas proposições que, embora aparentemente contraditórias, são complementares. A primeira é que a implantação antecipada produziu inequívoco efeito administrativo de primeira etapa: onde a concessão foi aberta, vales foram emitidos e retirados. A segunda é que os dados não permitem separar adequadamente esse fato institucional do contrafactual relevante — o que teria ocorrido, no mesmo período, nas dez capitais caso não tivessem sido escolhidas.

O coeficiente de DiD quantifica a abertura, mas não restaura comparabilidade. Seu pré-período não contém variação informativa do desfecho; contém a inexistência do programa. A hipótese de tendências paralelas torna-se, nesse contexto, largamente não testável. Ademais, o suporte comum limitado sugere que as capitais antecipadas foram selecionadas por características observáveis e, plausivelmente, não observáveis relacionadas à capacidade de implantação.

Essa constatação impede que a estimativa seja descrita como efeito do programa sobre acesso ao gás ou condições de vida. Tampouco autoriza generalização para municípios não capitais, cuja escala, infraestrutura e capacidade administrativa diferem substancialmente. O resultado pode, entretanto, ser interpretado como medida do impulso operacional imediato associado à concessão antecipada, desde que essa formulação seja acompanhada das ressalvas sobre seleção e zeros estruturais.

A contribuição mais ampla reside na demonstração de que o DAG, o escore de propensão e o DiD desempenham funções encadeadas, mas distintas. O DAG disciplina a escolha do conjunto de ajuste; o escore revela a fragilidade da positividade; o DiD expõe a insuficiência temporal do contrafactual. Nenhum deles, isoladamente ou em conjunto, legitima uma interpretação que o desenho institucional não suporta.

## 8 Limitações e ameaças à validade

Primeiro, a regra de escolha das dez capitais iniciais não foi integralmente documentada. Covariáveis não observadas, como preparação logística, acordos administrativos ou disponibilidade prévia de revendas, podem ter determinado simultaneamente a seleção e a capacidade de gerar emissões e retiradas.

Segundo, há apenas dez unidades tratadas, o que limita a precisão e a validade de aproximações assintóticas. Os intervalos apresentados devem ser lidos como diagnósticos, não como garantia de inferência exata. Uma versão confirmatória deveria empregar testes de permutação ou procedimentos adequados a poucos grupos tratados.

Terceiro, o programa anterior não fornece um pré-desfecho perfeitamente comparável. Transferência monetária e vale para retirada de botijão são mecanismos diferentes. O placebo histórico informa sobre trajetórias de cobertura social, mas não identifica a tendência contrafactual das retiradas.

Quarto, os registros da CGU contemplam retiradas observadas, não o universo completo de vales emitidos, expirados, cancelados ou não utilizados. A incorporação do VIS DATA melhora o denominador administrativo, mas não permite acompanhar coortes individuais de emissão até o desfecho final.

Quinto, pode haver interferência entre municípios. Famílias podem utilizar redes de revendas situadas fora do município de residência, e expansão de estoque ou credenciamento em uma localidade pode afetar localidades vizinhas, violando versões estritas da hipótese de não interferência (HUDGENS; HALLORAN, 2008).

Por fim, os achados dizem respeito à implantação operacional nas capitais com alguma comparabilidade observável. Eles não estimam efeitos sobre consumo domiciliar, insegurança energética, saúde ou renda disponível.

## 9 Conclusão

Este estudo investigou se as ondas de implantação do Gás do Povo poderiam sustentar uma avaliação baseada em DAG, escore de propensão e diferenças-em-diferenças. A resposta é matizada. A cronologia administrativa oferece um contraste real entre dez capitais antecipadas e dezessete capitais posteriores; entretanto, a sobreposição limitada, o balanceamento incompleto e a inexistência de pré-tendências observáveis do mesmo desfecho impedem que o DiD curto seja tratado como estimativa causal substantiva.

O pareamento por vizinho próximo mostrou-se particularmente inadequado, ao conservar apenas dois pares e agravar o desequilíbrio. A ponderação por sobreposição preservou mais informação e reduziu as diferenças observadas, mas não alcançou balanceamento suficiente. O DiD ponderado captou um aumento expressivo de emissões e retiradas, porém esse aumento traduz essencialmente a abertura administrativa do programa.

Em consequência, o artigo recomenda que as estimativas sejam apresentadas como evidência da implantação operacional imediata, e não como efeito do Gás do Povo sobre bem-estar. Uma agenda futura requer documentação dos critérios de escolha das capitais, histórico de credenciamento de revendas, dados de vales expirados e não utilizados e, sobretudo, um desfecho comparável em múltiplos períodos anteriores. A principal lição é metodológica: reconhecer a insuficiência do contrafactual não enfraquece a avaliação; ao contrário, preserva sua integridade científica.

## Declaração de uso de inteligência artificial

Ferramentas de inteligência artificial generativa foram utilizadas como apoio à organização da estrutura textual, à revisão linguística e à elaboração de código para processamento e visualização dos dados. A definição da pergunta de pesquisa, as decisões metodológicas, a validação das bases, a interpretação dos resultados e a responsabilidade pelo conteúdo permanecem sob supervisão do autor. Nenhuma referência ou evidência foi incorporada sem verificação nas fontes correspondentes.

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

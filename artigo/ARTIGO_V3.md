---
title: "Avaliação do Programa Gás do Povo: expansão territorial, desempenho operacional e inferência causal na implantação escalonada"
lang: pt-BR
---

# Resumo

Examina-se a transição do Auxílio Gás para o Programa Gás do Povo mediante métricas objetivas de alcance, equidade territorial e desempenho operacional. A análise combina registros municipais mensais do Ministério do Desenvolvimento e Assistência Social, do Portal da Transparência, do Cadastro Único e do IBGE, considerando a concessão antecipada em dez capitais, em novembro de 2025, e a inclusão das demais dezessete em janeiro de 2026. Um diagrama causal (DAG) orientou a seleção de variáveis anteriores à intervenção. Estimou-se a probabilidade de participação na primeira onda (escore de propensão), compararam-se técnicas de formação de pares entre capitais semelhantes e aplicou-se o método de diferenças-em-diferenças (DiD), que contrasta mudanças temporais entre grupos. A média nacional de famílias registradas passou de 5,22 para 14,81 milhões, com expansão em 99,57% dos municípios comparáveis. O Índice de Gini da cobertura territorial diminuiu de 0,453 para 0,212, embora a distância entre os percentis 90 e 10 tenha aumentado. A ponderação por sobreposição atingiu balanceamento satisfatório nas cinco covariáveis observadas, mas o suporte comum permaneceu restrito. Os testes placebo não identificaram diferenças estatisticamente significativas após correção para múltiplas comparações. Entre fevereiro e novembro de 2026, as capitais antecipadas registraram mais retiradas por família cadastrada, sem vantagem mensal uniforme ou maior expansão diferencial da cobertura. Conclui-se que os indicadores permitem avaliar a implantação operacional e orientar seu monitoramento, mas não demonstram, isoladamente, efeitos causais sobre consumo, bem-estar ou eficiência econômica.

**Palavras-chave:** Gás do Povo; avaliação de políticas públicas; inferência causal; desempenho operacional; desigualdade territorial.

# 1 Introdução

A avaliação de políticas públicas exige distinguir o alcance administrativo dos benefícios, sua distribuição territorial e os resultados concretos para a população. No caso do Auxílio Gás, o número de famílias beneficiárias caiu de 5.428.179, em fevereiro de 2025, para 5.019.842, em outubro daquele ano. Poucos meses após a implantação do Gás do Povo, os registros administrativos aproximaram-se de quinze milhões de famílias. Essa mudança oferece uma oportunidade para aplicar indicadores quantitativos de monitoramento e investigar os limites de estratégias de inferência causal baseadas em diferentes momentos de implementação.

A investigação articula três perguntas: (i) em que medida a transição ampliou o alcance e alterou a desigualdade territorial do atendimento? (ii) quais características observáveis se associam à seleção antecipada das capitais? e (iii) as capitais contempladas primeiro apresentaram desempenho operacional superior, inclusive depois da implantação nas demais localidades? A hipótese operacional é que a antecipação pode favorecer o aprendizado institucional e a organização da rede de atendimento. Trata-se de hipótese a ser confrontada com evidências, não de pressuposto de efetividade.

A contribuição metodológica consiste em integrar um grafo acíclico direcionado (DAG), técnicas de pareamento, diferenças-em-diferenças (DiD), diagnósticos de balanceamento e testes placebo à análise longitudinal de alcance. A avaliação considera não apenas o crescimento nacional, mas também a intensidade das retiradas, a regularidade do atendimento e a comparabilidade dos grupos. A proposta está alinhada à perspectiva de avaliação ex post de políticas públicas (BRASIL, 2018), segundo a qual indicadores de implementação, resultados e impactos devem ser explicitamente diferenciados.

# 2 Contexto institucional e ondas de implantação

O Gás do Povo sucedeu o Auxílio Gás dos Brasileiros, mas modificou o mecanismo de concessão. Enquanto o programa anterior operava predominantemente por transferência monetária periódica, o novo programa organiza a concessão de vales para retirada de botijões de gás liquefeito de petróleo (GLP) em revendas credenciadas. A mudança afeta o significado dos registros administrativos: o recebimento de recursos monetários não informa se a família comprou gás, e a inclusão no cadastro do novo programa não implica emissão ou retirada em todas as competências.

Segundo a cronologia administrativa documentada pelo MDS (BRASIL, 2025; BRASIL, 2026), a primeira concessão ocorreu em 24 de novembro de 2025, abrangendo dez capitais: Belém, Belo Horizonte, Fortaleza, Goiânia, Natal, Porto Alegre, Recife, Salvador, São Paulo e Teresina. Em 26 de janeiro de 2026, o programa foi estendido às outras dezessete capitais. A expansão nacional ocorreu principalmente em fevereiro e março de 2026, com a migração de beneficiários do programa anterior e a implementação da rede credenciada.

Os arquivos municipais do VIS DATA registram dez municípios em novembro de 2025, 27 em janeiro de 2026, 5.569 em fevereiro, 5.570 em março e 5.571 a partir de maio. Dezembro de 2025 não está disponível nessa extração e não foi imputado como zero. Assim, as duas ondas iniciais permitem uma comparação de curto prazo entre capitais, mas a rápida expansão nacional reduz drasticamente a disponibilidade de unidades ainda não tratadas.

A realização de uma implantação inicial em capitais é compatível com uma estratégia de operacionalização gradual. Todavia, não foi identificada, no conjunto documental utilizado, a regra integral de escolha das dez primeiras capitais. A distinção entre decisão logística, capacidade administrativa, vulnerabilidade social e fatores políticos requer evidências adicionais. A análise empírica deste artigo identifica diferenças observáveis entre os grupos, sem atribuir motivações aos responsáveis pela política pública.

# 3 Referencial metodológico

## 3.1 Grafo causal e hipóteses

Os DAGs explicitam hipóteses sobre a direção das relações causais e permitem distinguir causas comuns, mediadores e variáveis cujo condicionamento pode introduzir viés de seleção (GREENLAND; PEARL; ROBINS, 1999; PEARL, 2009). No desenho proposto, a participação na primeira onda constitui o tratamento. Porte populacional, condições socioeconômicas, cobertura histórica do Auxílio Gás e perfil das famílias são características anteriores que podem afetar simultaneamente a seleção e o desempenho operacional. Capacidade administrativa, rede logística preexistente e fatores políticos constituem confundidores potenciais não mensurados no ajuste principal.

![Figura 1 — DAG conceitual da implantação antecipada e do desempenho operacional. Fonte: elaboração própria. As setas representam hipóteses, não efeitos demonstrados.](../V3/figuras/v3_dag.png){width=98%}

A antecipação pode afetar os resultados diretamente, pela abertura administrativa do programa, ou indiretamente, pela experiência acumulada e pela expansão posterior da rede de revendas. Estes últimos fatores são potenciais mediadores; controlá-los indiscriminadamente bloquearia parte do efeito total de interesse. A estrutura do DAG não garante identificação: a ausência de medidas confiáveis das causas comuns não observadas impede afirmar que todos os caminhos de confundimento foram bloqueados. A análise tampouco se restringe às famílias que retiraram vales, evitando condicionar a amostra ao resultado da intervenção (COLE et al., 2010).

## 3.2 Escore de propensão, pareamento e ponderação

O escore de propensão corresponde à probabilidade de receber determinado tratamento, condicionada às características observadas (ROSENBAUM; RUBIN, 1983). Neste estudo, estima-se a probabilidade de uma capital integrar a primeira onda. O pareamento por escore de propensão (PSM) procura formar pares de capitais com probabilidades semelhantes. O *caliper* define a diferença máxima permitida entre os escores transformados em logitos, evitando comparações excessivamente distantes (AUSTIN, 2011; STUART, 2010).

A sobreposição entre as distribuições dos escores é denominada suporte comum. Quando as probabilidades dos grupos pouco se sobrepõem, a comparação depende de poucas unidades. A ponderação por sobreposição (*overlap weighting*) atribui maior peso a capitais com probabilidade menos determinada de pertencer a uma das ondas (LI; MORGAN; ZASLAVSKY, 2018). Essa abordagem concentra a análise em uma população de maior comparabilidade; não equivale automaticamente ao efeito médio entre todas as capitais tratadas. O balanceamento deve ser avaliado diretamente, pois proximidade do escore não assegura semelhança em todas as covariáveis (KING; NIELSEN, 2019).

## 3.3 Diferenças-em-diferenças e placebos

O DiD compara a mudança de um resultado no grupo tratado à mudança observada no grupo de comparação. Sob hipóteses como tendências paralelas na ausência do tratamento, ausência de antecipação relevante e comparabilidade das medidas, essa diferença pode aproximar um efeito causal (CUNNINGHAM, 2021; HUNTINGTON-KLEIN, 2022). Em implementações escalonadas, comparações entre unidades já tratadas devem ser interpretadas de acordo com seu estimando, evitando confundi-las com comparações em relação à ausência de tratamento (CALLAWAY; SANT'ANNA, 2021; GOODMAN-BACON, 2021; SUN; ABRAHAM, 2021).

Um teste placebo atribui uma intervenção fictícia a períodos anteriores à implantação real. Se o modelo identifica diferenças sistemáticas mesmo quando o programa ainda não existia, a credibilidade da interpretação causal pode ser reduzida. A recíproca não é verdadeira: a ausência de significância em testes de pré-tendência não confirma tendências paralelas, especialmente em amostras pequenas (ROTH, 2022; ROTH et al., 2023).

# 4 Dados e indicadores

## 4.1 Fontes e unidade de análise

A unidade de análise é município–competência. Utilizam-se dados de retiradas do Portal da Transparência (CGU), famílias beneficiárias e famílias com vale emitido do VIS DATA (MDS), histórico do Auxílio Gás e do Cadastro Único, indicadores populacionais e econômicos do IBGE e documentação administrativa das ondas de implantação. O painel municipal contém 334.260 observações (5.571 municípios × 60 competências), de dezembro de 2021 a novembro de 2026. Os 27 arquivos estaduais do VIS DATA contêm 61.314 registros municipais nas 13 competências publicadas entre novembro de 2025 e dezembro de 2026.

A junção entre bases utiliza códigos do IBGE, mediante correspondência unívoca entre os códigos de seis dígitos do VIS DATA e os de sete dígitos do painel. Foram verificadas a ausência de chaves duplicadas e a cobertura das junções. Não se transformam ausências de publicação em zeros, exceto quando a inexistência do programa ou a não habilitação administrativa determinam um zero estrutural do desfecho específico no exercício de DiD curto.

A análise nacional compara abril, junho, agosto e outubro de 2025 e 2026. A avaliação operacional das capitais utiliza fevereiro a novembro de 2026, dez competências comuns após a abertura das duas ondas. A delimitação evita atribuir a um grupo os dias adicionais de operação da primeira onda como vantagem de intensidade no período comum. Dezembro de 2026 não é utilizado, pois a série consolidada de retiradas e Cadastro Único termina em novembro.

## 4.2 Alcance, expansão e equidade territorial

Para cada município, o índice de expansão relativa (IER) divide a média de famílias registradas nas quatro competências de 2026 pela média das competências equivalentes de 2025. Exigem-se observações nas oito competências e denominador inicial positivo. O indicador não representa famílias únicas e não mensura o número de botijões adquiridos. Dos 5.571 municípios, três não integram o cálculo relativo: São Felipe D'Oeste (RO), Três Arroios (RS) e Boa Esperança do Norte (MT), por base nula ou ausente e/ou falta de informação em uma competência. A análise territorial utiliza a amostra comum de 5.568 municípios.

A taxa de alcance municipal $T_{ia}$ corresponde à média, em junho, agosto e outubro do ano $a$, das razões mensais entre famílias beneficiárias e famílias cadastradas no CadÚnico, multiplicadas por cem. Abril de 2025 não está disponível no denominador da extração utilizada. O Cadastro Único abrange também famílias que não satisfazem todos os requisitos dos programas; assim, a taxa não representa a proporção de elegíveis efetivamente atendidos.

Para aferir a dispersão relativa, propõe-se a denominação **Índice de Gini da cobertura territorial do programa (GCT)**. Trata-se da aplicação do coeficiente de Gini à distribuição das taxas municipais de alcance, e não do Gini de renda ou de um indicador oficial padronizado. Com $n$ municípios de peso igual e média $\overline{T}_a>0$, define-se:

$$GCT_a=\frac{\sum_{i=1}^{n}\sum_{j=1}^{n}|T_{ia}-T_{ja}|}{2n^2\overline{T}_a}.$$

Quanto mais próximo de zero, mais homogêneas são as taxas relativas entre municípios. A curva de Lorenz representa a proporção acumulada da soma das taxas, ordenadas do menor para o maior valor. A avaliação é complementada pelo coeficiente de variação, pela razão entre os percentis 90 e 10 (P90/P10) e pela diferença P90−P10, expressa em pontos percentuais. Esta última captura a distância absoluta entre posições da distribuição. Recalculam-se os indicadores com o denominador municipal do CadÚnico de outubro de 2025 fixado, para examinar a sensibilidade à alteração da base cadastral.

## 4.3 Tratamento, covariáveis e desfechos

O tratamento $D_i=1$ indica pertencimento à primeira onda (dez capitais); $D_i=0$ corresponde às dezessete posteriores. Para o escore, utilizam-se cinco covariáveis pré-tratamento: logaritmo da população de 2025, famílias do CadÚnico por mil habitantes em outubro de 2025, média da cobertura do Auxílio Gás entre fevereiro de 2024 e outubro de 2025, média da proporção de responsáveis familiares femininas nesse intervalo e logaritmo do PIB per capita.

A auditoria do painel identificou que o PIB per capita efetivamente incorporado ao modelo original é de **2021**, embora existam no projeto séries econômicas até 2023. Mantém-se a variável de 2021 para assegurar a reprodução e a comparabilidade dos modelos. A anterioridade ao Gás do Povo evita contaminação pelo tratamento, mas a defasagem pode limitar a capacidade explicativa. PIB per capita mede produção econômica por habitante e não se confunde com renda domiciliar per capita ou desigualdade de renda. Não foram incluídos indicadores políticos, Gini de renda, preços locais ou quantidade histórica de revendas, por falta de medidas comparáveis integradas ao painel.

Os desfechos operacionais são (i) famílias com vale emitido por mil cadastradas; (ii) registros de retirada por mil cadastradas; (iii) taxa de alcance por cem cadastradas; (iv) retiradas acumuladas por mil famílias beneficiárias médias durante o período; e (v) desvio-padrão temporal da taxa de retiradas por mil cadastradas. O quarto indicador admite valores superiores a mil, pois registra eventos em múltiplas competências e não famílias distintas. O quinto mede variabilidade mensal, não qualidade do atendimento por si só. A emissão e a retirada podem ocorrer em meses diferentes; sua razão contemporânea não é taxa definitiva de resgate.

# 5 Estratégia empírica

## 5.1 Distribuição territorial e série histórica

Além da comparação de competências equivalentes, utiliza-se regressão segmentada descritiva com 24 pontos bimestrais anteriores ao novo regime e quatro posteriores. O modelo inclui intercepto, tempo em bimestres centrado em abril de 2026, indicador do novo regime e interação entre ambos. Os erros-padrão utilizam correção HAC de uma defasagem na sequência observada. São testados inícios alternativos em fevereiro de 2023 e 2024. O intervalo de transição não integra a regressão, mas sua distância no calendário é preservada. A diferença de nível é interpretada como mudança nos registros administrativos, e não como impacto causal da reforma, dada a alteração institucional e a ausência de controle nacional contemporâneo.

## 5.2 Modelagem da seleção e ajuste dos grupos

O escore é estimado mediante regressão logística regularizada, com covariáveis padronizadas e penalização L2. A especificação de referência utiliza $C=1$, sendo $C$ o inverso da intensidade da regularização; testam-se também $C=0,1$ e $C=10$. Para os grupos antecipado e posterior, os pesos de sobreposição são, respectivamente, $1-e(X_i)$ e $e(X_i)$. A escolha da especificação de melhor balanceamento considera exclusivamente as covariáveis, independentemente da magnitude ou da significância dos desfechos.

O pareamento é implementado sem e com reposição, com calipers de 0,1; 0,2; 0,25 e 0,3 desvio-padrão do logito. No pareamento sem reposição, a restrição de distância é aplicada antes da otimização, maximizando o número de pares admissíveis e, em seguida, minimizando a distância total. A estratégia da versão anterior, que filtrava os pares após a otimização, é preservada como referência. Inclui-se ainda o pareamento pela distância multivariada de Mahalanobis sujeito ao caliper de 0,2.

O balanceamento utiliza a diferença média padronizada (SMD), com denominador fixo calculado na amostra original, permitindo comparação direta entre especificações. O valor absoluto de 0,10 é empregado como referência diagnóstica, não como garantia de ausência de viés. Avalia-se também o tamanho efetivo da amostra ponderada, $ESS=(\sum_i w_i)^2/\sum_i w_i^2$, por grupo. Pesos concentrados reduzem a informação efetivamente disponível.

## 5.3 DiD, testes placebo e análise operacional posterior

O primeiro DiD compara outubro e novembro de 2025:

$$Y_{it}=\alpha+\beta D_i+\gamma Pós_t+\delta(D_i\times Pós_t)+\varepsilon_{it}.$$

O coeficiente $\delta$ representa a diferença entre as mudanças médias. Estima-se por mínimos quadrados, com e sem ponderação, e erros-padrão agrupados por capital. Em outubro, as emissões e retiradas do Gás do Povo são zeros estruturais; em novembro, somente as capitais antecipadas estavam habilitadas. O estimando substantivo ideal seria o efeito da antecipação sobre a operação na janela anterior à segunda onda. O contraste empírico, entretanto, registra principalmente a abertura administrativa, sem trajetória prévia observável do mesmo desfecho.

O segundo DiD aplica a mesma estrutura a uma medida harmonizada de alcance administrativo, por cem famílias cadastradas. O pré-período é a média de junho, agosto e outubro de 2025 (Auxílio Gás), e o pós-período, a média dos mesmos meses de 2026 (Gás do Povo). Estima-se também com o CadÚnico de outubro de 2025 fixo. Como ambos os grupos estão tratados em 2026 e as modalidades são distintas, o coeficiente expressa diferença de mudanças associada à posição na sequência de implantação, não o efeito causal do Gás do Povo em relação à sua inexistência.

Os testes placebo utilizam a cobertura histórica do Auxílio Gás. A análise de referência reproduz a janela agosto–outubro de 2025 e a inclinação diferencial prévia ponderadas. Adicionalmente, simulam-se intervenções em junho de 2023, junho de 2024, junho, agosto e outubro de 2025. Os placebos adicionais são brutos, sem covariáveis medidas após cada data fictícia. A comparação abril–junho de 2025 não é estimável por falta de denominador em abril; utiliza-se fevereiro–junho como alternativa, com janela mais longa. Os valores-p dos cinco placebos estimáveis são ajustados pelo método de Holm. Um diagnóstico exploratório com 10 mil permutações de dez rótulos de primeira onda, semente 20261230, compara a estatística observada de agosto–outubro de 2025 com diferenças sob outras composições de grupos. Como a alocação real não foi aleatória, a proporção extrema simulada não constitui teste causal exato de randomização.

Por fim, comparam-se as trajetórias mensais e as médias de desempenho de fevereiro a novembro de 2026. As ponderações permanecem fixas e utilizam somente covariáveis anteriores à implantação. Essa análise investiga diferenças associadas à experiência acumulada, sem pressupor identificação causal da aprendizagem institucional. Os intervalos e valores-p dos DiDs são aproximações exploratórias, especialmente frágeis no pareamento com quatro ou seis capitais (CONLEY; TABER, 2011; FERMAN; PINTO, 2019).

# 6 Resultados

## 6.1 Expansão nacional e regional

A média nacional de famílias beneficiárias registradas passou de 5.222.849,5 nas competências comparáveis de 2025 para 14.807.095,8 em 2026, crescimento de 183,51%, correspondente a aproximadamente 9,58 milhões de registros familiares adicionais por competência. A menor contagem de 2026, em outubro (14.703.224), supera em mais de nove milhões a maior de 2025, em abril (5.374.619).

A regressão segmentada aponta diferença de nível de 9,55 milhões de famílias em abril de 2026 em relação à projeção linear da série anterior (IC95% aproximado: 9,33 a 9,78 milhões). Quando a série anterior começa em fevereiro de 2023 e 2024, a diferença de nível é de 9,71 e 9,91 milhões, respectivamente. A mudança da inclinação varia de sinal, não sustentando a interpretação de aceleração persistente. A série posterior possui somente quatro pontos, razão pela qual a estabilidade do resultado de nível deve ser entendida como evidência descritiva.

Na amostra comum de 5.568 municípios, houve expansão média em 5.544 (99,57%), estabilidade em um e retração em 23. Em 3.986 municípios, a média ao menos duplicou; em 2.673, ao menos triplicou. Houve crescimento em todos os quatro pares de competências em 4.482 municípios (80,50%), enquanto oito apresentaram retração nas quatro comparações.

**Tabela 1 — Expansão regional, média das quatro competências comparáveis.**

| Região | Municípios | Incremento médio de famílias | Expansão (%) |
|:--|--:|--:|--:|
| Centro-Oeste | 467 | 604.589,5 | 301,72 |
| Norte | 449 | 1.504.632,0 | 297,09 |
| Sul | 1.190 | 659.125,8 | 186,82 |
| Nordeste | 1.794 | 4.364.715,3 | 176,68 |
| Sudeste | 1.668 | 2.450.895,5 | 144,79 |

Fonte: elaboração própria, MDS/VIS DATA. Amostra comum. As médias fracionárias representam a média aritmética entre competências, não frações de famílias em determinado mês.

O Centro-Oeste apresentou a maior expansão proporcional, mas o Nordeste respondeu pelo maior acréscimo absoluto. A distinção é relevante para a gestão, pois taxas de crescimento muito elevadas podem refletir bases iniciais pequenas. Os resultados confirmam que a ampliação administrativa não se restringiu às capitais ou aos municípios populosos.

## 6.2 Equidade da cobertura territorial

A taxa média municipal de alcance passou de 13,40 para 32,96 famílias beneficiárias por cem cadastradas. O GCT diminuiu de 0,453 para 0,212, redução relativa de aproximadamente 53,2%. O coeficiente de variação e a razão entre os percentis 90 e 10 também diminuíram. Entretanto, a distância absoluta entre os mesmos percentis aumentou de 29,46 para 31,24 pontos percentuais.

**Tabela 2 — Indicadores de equidade territorial.**

| Indicador | 2025 | 2026 |
|:--|--:|--:|
| Alcance médio (%) | 13,40 | 32,96 |
| GCT | 0,453 | 0,212 |
| Coeficiente de variação | 0,854 | 0,372 |
| P10 (%) | 2,38 | 18,14 |
| P90 (%) | 31,84 | 49,39 |
| Razão P90/P10 | 13,40 | 2,72 |
| Diferença P90−P10 (p.p.) | 29,46 | 31,24 |
| GCT com CadÚnico fixo | 0,452 | 0,209 |
| Diferença P90−P10 com CadÚnico fixo (p.p.) | 29,51 | 31,98 |

Fonte: elaboração própria, MDS/VIS DATA e CadÚnico. 5.568 municípios com peso igual; médias de junho, agosto e outubro.

![Figura 2 — Curvas de Lorenz empíricas da cobertura territorial em 2025 e 2026. Fonte: elaboração própria. As curvas utilizam a distribuição observada das taxas municipais.](../V3/figuras/v3_lorenz.png){width=90%}

A queda da dispersão relativa é compatível com a expansão proporcionalmente mais intensa nas posições inferiores da distribuição. O décimo percentil avançou de 2,38% para 18,14%, enquanto o nonagésimo avançou de 31,84% para 49,39%. O primeiro cresceu mais em termos proporcionais, porém menos em pontos percentuais. Com o denominador cadastral fixo, a queda do GCT e o aumento da distância absoluta persistiram. Essa evidência não significa redução da desigualdade de renda ou demonstração de atendimento integral às famílias elegíveis.

## 6.3 Características associadas à escolha das capitais

As capitais da primeira onda apresentavam, em média, aproximadamente 2,70 milhões de habitantes, contra 1,31 milhão nas demais. A cobertura histórica média do Auxílio Gás era de 127,76 por mil famílias cadastradas, contra 84,85. A maior diferença padronizada entre os grupos refere-se ao logaritmo da população (1,013), seguida da cobertura anterior do Auxílio Gás (0,682). O PIB per capita médio de 2021 era de R$ 36.059 nas capitais antecipadas e R$ 42.517 nas posteriores. Os dados demonstram associação com porte populacional e atendimento anterior, sem comprovar que esses tenham sido os critérios decisórios utilizados pelo MDS.

O escore de referência produziu suporte comum entre 0,156 e 0,699: apenas seis das dez capitais antecipadas e oito das dezessete posteriores pertencem a esse intervalo. O resultado desfavorece a hipótese de uma alocação praticamente aleatória entre unidades observacionalmente equivalentes. Como a amostra possui somente 27 unidades e não inclui indicadores políticos ou logísticos pré-tratamento, não se pode distinguir empiricamente os motivos técnicos, administrativos ou políticos da escolha inicial.

## 6.4 Sensibilidade do pareamento e balanceamento

O algoritmo anterior formava dois pares válidos após a filtragem por caliper de 0,2: Porto Alegre–Curitiba e Goiânia–Brasília. Com o caliper imposto antes da otimização e a prioridade de maximizar o número de pares admissíveis, obtêm-se três pares: Natal–Rio de Janeiro, Porto Alegre–Curitiba e Goiânia–São Luís. A alteração do algoritmo amplia a amostra, mas não resolve o desequilíbrio multivariado. Com reposição, o caliper de 0,2 admite seis pares e utiliza apenas três controles distintos.

**Tabela 3 — Diagnósticos selecionados de balanceamento e sensibilidade.**

| Estratégia | Pares | ESS 1ª / 2ª onda | Maior \|SMD\| |
|:--|--:|:--|--:|
| Sem ajuste | — | 10,00 / 17,00 | 1,013 |
| PSM original | 2 | 2,00 / 2,00 | 1,064 |
| PSM 0,2 sem reposição | 3 | 3,00 / 3,00 | 1,170 |
| PSM 0,2 com reposição | 6 | 6,00 / 2,00 | 0,982 |
| PSM 0,3 sem reposição | 4 | 4,00 / 4,00 | 0,588 |
| Mahalanobis + caliper 0,2 | 3 | 3,00 / 3,00 | 0,596 |
| Sobreposição (C = 1) | — | 7,82 / 10,25 | 0,313 |
| Sobreposição (C = 10) | — | 5,80 / 6,72 | 0,062 |

Fonte: elaboração própria. O denominador da SMD é fixado antes do ajuste; por isso, os valores do PSM original não são diretamente comparáveis ao diagnóstico anterior, que recalculava a variância em cada subamostra. A tabela completa contempla todos os calipers e ambas as formas de reposição.

![Figura 3 — Sensibilidade do balanceamento entre as técnicas de ajuste. Fonte: elaboração própria. A linha tracejada representa a referência de 0,10 para o maior valor absoluto de SMD.](../V3/figuras/v3_sensibilidade.png){width=98%}

A ponderação por sobreposição com $C=10$ alcançou valores absolutos de SMD inferiores a 0,10 nas cinco covariáveis, com média de 0,042 e máximo de 0,062. Contudo, somente quatro capitais antecipadas e oito posteriores permanecem dentro do intervalo comum dos escores dessa especificação. Os tamanhos efetivos diminuíram para 5,80 e 6,72. Portanto, o melhor balanceamento das características observadas é obtido à custa de concentração de pesos e de menor suporte. A análise conserva a especificação de referência ($C=1$) e apresenta a alternativa de melhor balanceamento como sensibilidade; nenhum PSM testado alcançou balanceamento adequado em todas as covariáveis.

## 6.5 DiD operacional, placebos e diferenças de cobertura

O DiD outubro–novembro de 2025 reproduz a estimativa ponderada de referência de 221,98 famílias com vale emitido e 157,62 retiradas por mil famílias cadastradas. O IC95% aproximado das retiradas é 113,59 a 201,65. Com a ponderação de melhor balanceamento ($C=10$), os respectivos contrastes são 212,46 e 148,60 por mil. No pareamento de três pares, os contrastes são 177,19 e 117,46 por mil. A magnitude positiva é consistente com a abertura antecipada do programa, mas a comparação envolve zeros estruturais no período anterior e não capta consumo de gás sob a política precedente.

O placebo de referência, agosto–outubro de 2025, reproduz −0,71 por mil (p = 0,653). O teste de inclinação diferencial anterior, com dez competências bimestrais observadas, reproduz −0,09 por bimestre (p = 0,930). A Figura 4 apresenta as trajetórias históricas brutas da cobertura do Auxílio Gás.

![Figura 4 — Evolução anterior da cobertura do Auxílio Gás nos grupos de capitais. Fonte: elaboração própria. Médias brutas nas competências publicadas.](../V3/figuras/v3_pre_trajetorias.png){width=95%}

**Tabela 4 — Testes placebo temporais sobre o Auxílio Gás.**

| Janela fictícia | DiD por mil | IC95% aproximado | p bruto | p Holm |
|:--|--:|:--|--:|--:|
| Abr–jun/2023 | −1,82 | [−3,64; 0,00] | 0,050 | 0,251 |
| Abr–jun/2024 | −0,40 | [−2,94; 2,14] | 0,756 | 0,756 |
| Abr–jun/2025 | n.d. | n.d. | n.d. | n.d. |
| Fev–jun/2025 | −2,46 | [−5,89; 0,98] | 0,161 | 0,629 |
| Jun–ago/2025 | −1,75 | [−4,61; 1,10] | 0,228 | 0,629 |
| Ago–out/2025 | −1,74 | [−4,14; 0,67] | 0,157 | 0,629 |

Fonte: elaboração própria. Modelos brutos, 27 capitais nas cinco janelas estimáveis. A primeira estimativa possui p = 0,05014, acima de 0,05, antes de arredondamento. n.d. = não disponível, pela ausência de CadÚnico em abril de 2025. A janela fevereiro–junho possui duração distinta.

![Figura 5 — Coeficientes dos placebos temporais e intervalos aproximados de 95%. Fonte: elaboração própria.](../V3/figuras/v3_placebos.png){width=95%}

Nenhum placebo apresentou significância a 5% após correção de Holm. A permutação exploratória de agosto–outubro de 2025 produziu proporção extrema de 9,74% em relação à estatística bruta observada de −1,74 por mil, em 10 mil composições fictícias. O resultado não constitui evidência de randomização real ou comprovação das tendências paralelas. O histórico refere-se à política monetária anterior, e o número de capitais reduz a potência estatística.

O DiD de cobertura administrativa harmonizada, entre as médias de junho, agosto e outubro de 2025 e 2026, apresenta contraste bruto de −2,64 pontos percentuais (p = 0,410), ponderado de referência de −1,72 (p = 0,625) e de melhor balanceamento de −2,02 (IC95% aproximado: −9,65 a 5,61; p = 0,604). Fixando o CadÚnico de outubro de 2025, o último contraste é −2,37 pontos percentuais (p = 0,549). Assim, não se observa aumento diferencial estatisticamente detectável da cobertura em favor das capitais antecipadas. A interpretação permanece descritiva, pois o grupo posterior também recebeu a política e o significado dos registros mudou entre os regimes.

## 6.6 Desempenho operacional após a segunda onda

A comparação das dez competências comuns de fevereiro a novembro de 2026 permite investigar se a vantagem inicial subsistiu após a inclusão das demais capitais. Os resultados variam conforme o indicador e o ajuste. A Tabela 5 apresenta as médias municipais ponderadas com as duas especificações de sobreposição.

**Tabela 5 — Desempenho operacional por onda, fevereiro–novembro de 2026.**

| Indicador | C=1: 1ª onda | C=1: 2ª onda | C=10: 1ª onda | C=10: 2ª onda |
|:--|--:|--:|--:|--:|
| Emissões mensais / mil CadÚnico | 104,64 | 103,29 | 100,17 | 103,18 |
| Retiradas mensais / mil CadÚnico | 69,77 | 59,65 | 66,07 | 59,58 |
| Alcance médio (%) | 30,69 | 31,43 | 29,30 | 31,44 |
| Retiradas acumuladas / mil beneficiárias médias | 2.249,59 | 1.879,44 | 2.231,87 | 1.874,84 |
| Desvio temporal da taxa de retiradas | 59,18 | 41,47 | 55,95 | 40,95 |

Fonte: elaboração própria, CGU, VIS DATA e CadÚnico. Médias por capital e ponderação fixa pré-tratamento. Emissões correspondem a famílias com vale emitido; retiradas correspondem a registros. O indicador acumulado não é proporção de famílias distintas nem taxa de resgate.

Na especificação de melhor balanceamento, as capitais antecipadas registraram 6,49 retiradas adicionais por mil famílias cadastradas em média mensal (66,07 contra 59,58), aproximadamente 10,9% a mais em relação à média do grupo posterior. O contraste bruto foi de 14,32 por mil e o de referência, de 10,12 por mil. A diferença positiva de retiradas não foi acompanhada de maior cobertura ou de maior média de emissões na especificação com $C=10$. As retiradas acumuladas por mil famílias beneficiárias médias foram também superiores no grupo antecipado, mas o desvio temporal foi maior, indicando maior oscilação da taxa de retiradas.

![Figura 6 — Trajetórias mensais de retiradas por mil famílias cadastradas após a segunda onda. Fonte: elaboração própria. Ponderação por sobreposição, C = 10.](../V3/figuras/v3_retiradas_rate.png){width=98%}

O exame mensal mostra que a primeira onda supera a segunda em retiradas em somente cinco das dez competências, com inversões de sinal pronunciadas. Na especificação $C=10$, a diferença média foi de 2,35 retiradas por mil entre fevereiro e junho e de 10,63 entre julho e novembro. Esse comportamento é compatível com calendários de emissão e utilização distintos, sem demonstrar uma vantagem operacional uniforme. A cobertura das antecipadas foi menor em todas as dez competências com essa ponderação. A hipótese de aprendizado institucional permanece plausível, mas não identificada: diferenças de demanda, logística, calendário, composição das famílias e fatores não observados podem explicar parte dos contrastes.

# 7 Discussão e implicações para a avaliação de políticas públicas

A combinação entre os indicadores territoriais e operacionais permite distinguir três dimensões. A primeira é a escala administrativa: a expansão ocorreu em praticamente todo o território, com maior incremento absoluto no Nordeste e maior variação percentual no Centro-Oeste. A segunda é a equidade: a dispersão relativa caiu, enquanto a distância absoluta entre posições da distribuição aumentou. A terceira é o desempenho das ondas: a implantação antecipada registra maior intensidade média de retiradas, mas não maior expansão diferencial da cobertura, tampouco vantagem mensal uniforme.

O ganho de balanceamento na ponderação com menor regularização é metodologicamente informativo. Ele revela que a conclusão da primeira versão não decorria exclusivamente da impossibilidade de aproximar as médias observadas. Entretanto, a concentração de pesos, o suporte comum restrito e os confundidores não observados tornam inadequado converter o melhor ajuste em evidência causal. O pareamento constitui parte central do diagnóstico, justamente porque explicita quais comparações não são sustentadas pelos dados disponíveis.

A intensidade de retiradas é indicador de desempenho, não medida completa de eficiência econômica. Para avaliar eficiência em sentido estrito seria necessário relacionar resultados aos custos operacionais, à capacidade da rede de atendimento e aos recursos empregados. Uma ampliação do estoque de famílias registradas também não garante redução de pobreza energética. A modalidade anterior não registra o consumo domiciliar de GLP, e a nova base agregada não acompanha cada vale da emissão ao vencimento.

Recomenda-se um painel de monitoramento com indicadores de alcance, equidade relativa e absoluta, retiradas por beneficiária, regularidade de atendimento e, quando disponíveis, taxa de resgate de cada coorte até o vencimento e tempo entre emissão e retirada. A desagregação por disponibilidade e distância de revendas permitiria investigar barreiras operacionais, distinguindo concessão administrativa de utilização efetiva. O GCT não deve substituir medidas de focalização segundo pobreza ou elegibilidade, mas complementá-las.

# 8 Limitações e ameaças à validade

Primeiro, a seleção das capitais não foi aleatória nem integralmente documentada. Condições políticas e administrativas, rede de revendas prévia, preços e demanda de GLP não foram incorporados ao ajuste. A análise das covariáveis observadas não identifica as motivações dos gestores. Segundo, existem somente dez capitais antecipadas e dezessete posteriores. Os diagnósticos de balanceamento e os intervalos devem ser lidos com cautela: a concentração dos pesos reduz a amostra efetiva, e a inferência assintótica em poucos grupos pode ser imprecisa.

Terceiro, o DiD inicial compara desfechos inexistentes antes da implantação, enquanto os placebos utilizam um desfecho de cobertura de outra política. A ausência de diferenças detectáveis não comprova tendências paralelas. O DiD entre 2025 e 2026 compara mudanças de alcance administrativo em mecanismos distintos, quando os dois grupos já estão tratados. Quarto, dados agregados de emissão e retirada não permitem calcular a taxa de resgate de coortes individuais ou medir consumo doméstico, despesas, bem-estar e eficiência econômica. Quinto, famílias podem utilizar revendas situadas em outras localidades, criando possível interferência entre municípios (HUDGENS; HALLORAN, 2008).

A defasagem do PIB per capita de 2021 e a inexistência de medida comparável de renda familiar para todas as capitais no painel podem limitar a representação da vulnerabilidade local. A comparação nacional de registros requer cautela porque a transferência monetária e o cadastro de beneficiárias do vale não são unidades substantivamente idênticas. Os resultados não devem ser interpretados como famílias adicionais causalmente beneficiadas pela reforma.

# 9 Conclusão

A aplicação integrada de DAG, pareamento, diferenças-em-diferenças, testes placebo e métricas de distribuição territorial forneceu evidências relevantes sobre a implantação do Gás do Povo. A primeira pergunta de pesquisa foi respondida pela expansão média de 183,51% nos registros nacionais e pelo crescimento em 99,57% dos municípios comparáveis. A redução do GCT de 0,453 para 0,212 evidenciou maior homogeneidade relativa das taxas municipais, embora a distância P90−P10 tenha aumentado 1,78 ponto percentual. Essas conclusões persistiram com denominador cadastral fixo.

Quanto à seleção das capitais, porte populacional e cobertura anterior do Auxílio Gás foram as características que mais distinguiram os grupos. O pareamento permaneceu insuficiente, apesar da sensibilidade a diferentes calipers e técnicas. A ponderação de melhor balanceamento atingiu SMD máximo de 0,062 nas cinco covariáveis observadas, mas não eliminou as limitações de suporte comum, tamanho efetivo e confundimento não mensurado. Os dados não permitem concluir se a ordenação das ondas decorreu de critérios políticos, logísticos ou administrativos específicos.

No plano operacional, a primeira onda apresentou maior intensidade média de retiradas após a segunda etapa: 66,07 contra 59,58 por mil famílias cadastradas na especificação de melhor balanceamento. Entretanto, a vantagem ocorreu em somente cinco das dez competências, não se refletiu em cobertura superior e não foi acompanhada de aumento diferencial estatisticamente detectável da cobertura entre os regimes. Os placebos históricos não revelaram diferenças significativas após correção de Holm, mas são insuficientes para demonstrar tendências paralelas do novo desfecho.

Conclui-se que a estratégia empírica permite avaliar a expansão, a equidade territorial e o desempenho operacional, com resultados quantitativos passíveis de reprodução. A identificação causal substantiva dos efeitos da antecipação e a avaliação da eficiência econômica permanecem condicionadas à comparabilidade dos desfechos, à mensuração das causas comuns e ao acesso a dados de custos e resgate individual. A contribuição do estudo consiste, portanto, não apenas em mensurar a implantação, mas em explicitar quais inferências podem ser sustentadas pelas informações atualmente disponíveis.

# Declaração de uso de inteligência artificial

Ferramentas de inteligência artificial generativa foram utilizadas como apoio à elaboração de códigos, ao processamento e à visualização de dados e à revisão textual. As análises adicionais foram executadas em ambiente computacional, com registro dos arquivos utilizados, parâmetros e resultados. A definição da pergunta de pesquisa, a revisão das decisões metodológicas, a validação substantiva das fontes e a responsabilidade acadêmica pelo conteúdo permanecem sob supervisão do autor.

# Referências

ABADIE, Alberto. Semiparametric difference-in-differences estimators. The Review of Economic Studies, v. 72, n. 1, p. 1–19, 2005. DOI: https://doi.org/10.1111/0034-6527.00321.

AUSTIN, Peter C. An introduction to propensity score methods for reducing the effects of confounding in observational studies. Multivariate Behavioral Research, v. 46, n. 3, p. 399–424, 2011. DOI: https://doi.org/10.1080/00273171.2011.568786.

BRASIL. Presidência da República. Casa Civil. Avaliação de políticas públicas: guia prático de análise ex post. Brasília, DF: Casa Civil, 2018. v. 2.

BRASIL. Ministério do Desenvolvimento e Assistência Social, Família e Combate à Fome. Informe Gás do Povo nº 01. Brasília, DF: MDS, 2025. Disponível em: https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo/informes/informe-gas-do-povo-no01. Acesso em: 25 dez. 2026.

BRASIL. Ministério do Desenvolvimento e Assistência Social, Família e Combate à Fome. Informe Gás do Povo nº 02. Brasília, DF: MDS, 2026. Disponível em: https://www.gov.br/mds/pt-br/acoes-e-programas/gas-do-povo/informes/informe-gas-do-povo-no02. Acesso em: 25 dez. 2026.

CALLAWAY, Brantly; SANT’ANNA, Pedro H. C. Difference-in-differences with multiple time periods. Journal of Econometrics, v. 225, n. 2, p. 200–230, 2021. DOI: https://doi.org/10.1016/j.jeconom.2020.12.001.

COLE, Stephen R. et al. Illustrating bias due to conditioning on a collider. International Journal of Epidemiology, v. 39, n. 2, p. 417–420, 2010. DOI: https://doi.org/10.1093/ije/dyp334.

CONLEY, Timothy G.; TABER, Christopher R. Inference with “difference in differences” with a small number of policy changes. The Review of Economics and Statistics, v. 93, n. 1, p. 113–125, 2011.

CRUMP, Richard K. et al. Dealing with limited overlap in estimation of average treatment effects. Biometrika, v. 96, n. 1, p. 187–199, 2009.

CUNNINGHAM, Scott. Causal inference: the mixtape. New Haven: Yale University Press, 2021.

FACURE, Matheus. Causal inference for the brave and true. [S. l.], [s. d.]. Disponível em: https://matheusfacure.github.io/python-causality-handbook/landing-page.html. Acesso em: 25 dez. 2026.

FERMAN, Bruno; PINTO, Cristine. Inference in differences-in-differences with few treated groups and heteroskedasticity. The Review of Economics and Statistics, v. 101, n. 3, p. 452–467, 2019.

GERTLER, Paul J. et al. Avaliação de impacto na prática. 2. ed. Washington, DC: Banco Interamericano de Desenvolvimento; Banco Mundial, 2018.

GOODMAN-BACON, Andrew. Difference-in-differences with variation in treatment timing. Journal of Econometrics, v. 225, n. 2, p. 254–277, 2021.

GREENLAND, Sander; PEARL, Judea; ROBINS, James M. Causal diagrams for epidemiologic research. Epidemiology, v. 10, n. 1, p. 37–48, 1999.

HUDGENS, Michael G.; HALLORAN, M. Elizabeth. Toward causal inference with interference. Journal of the American Statistical Association, v. 103, n. 482, p. 832–842, 2008.

HUNTINGTON-KLEIN, Nick. The effect: an introduction to research design and causality. Boca Raton: CRC Press, 2022.

KING, Gary; NIELSEN, Richard. Why propensity scores should not be used for matching. Political Analysis, v. 27, n. 4, p. 435–454, 2019.

LI, Fan; MORGAN, Kari Lock; ZASLAVSKY, Alan M. Balancing covariates via propensity score weighting. Journal of the American Statistical Association, v. 113, n. 521, p. 390–400, 2018.

PEARL, Judea. Causality: models, reasoning, and inference. 2. ed. Cambridge: Cambridge University Press, 2009.

ROSENBAUM, Paul R.; RUBIN, Donald B. The central role of the propensity score in observational studies for causal effects. Biometrika, v. 70, n. 1, p. 41–55, 1983.

ROTH, Jonathan. Pretest with caution: event-study estimates after testing for parallel trends. American Economic Review: Insights, v. 4, n. 3, p. 305–322, 2022.

ROTH, Jonathan et al. What’s trending in difference-in-differences? A synthesis of the recent econometrics literature. Journal of Econometrics, v. 235, n. 2, p. 2218–2244, 2023.

STUART, Elizabeth A. Matching methods for causal inference: a review and a look forward. Statistical Science, v. 25, n. 1, p. 1–21, 2010.

SUN, Liyang; ABRAHAM, Sarah. Estimating dynamic treatment effects in event studies with heterogeneous treatment effects. Journal of Econometrics, v. 225, n. 2, p. 175–199, 2021.

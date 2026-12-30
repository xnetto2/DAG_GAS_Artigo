from pathlib import Path
import subprocess,tempfile
r=Path(__file__).resolve().parents[1]
a=r/'artigo'
s=(a/'ESBOCO_ARTIGO.md').read_text(encoding='utf-8-sig')
def part(x,y):return s[s.index(x):s.index(y)]
t="""# Ondas de implantação do Gás do Povo: alcance e desigualdade territorial na transição do Auxílio Gás

## Resumo

Como a desigualdade entre municípios pode cair enquanto a distância entre eles aumenta? A transição do Auxílio Gás para o Gás do Povo revela por que a escolha da métrica importa. Na comparação de quatro meses equivalentes de 2025 e 2026, a média nacional de famílias beneficiárias passou de 5,22 milhões para 14,81 milhões. O alcance cresceu em 99,57% dos municípios comparáveis. Nos três meses com dados do Cadastro Único em ambos os anos, a desigualdade relativa das taxas municipais de atendimento, medida pelo índice de Gini, caiu de 0,453 para 0,212. Já a distância entre dois pontos da distribuição, os percentis 90 e 10, aumentou de 29,46 para 31,24 pontos percentuais. Para investigar o que se pode atribuir à implantação antecipada nas capitais, o estudo recorreu à inferência causal. Para mapear possíveis causas comuns, utilizou um grafo acíclico direcionado (DAG). Para estimar a probabilidade de ingresso na primeira onda, calculou o escore de propensão. A busca por capitais semelhantes, por meio do pareamento por escore de propensão (PSM), preservou apenas dois pares. A comparação das mudanças entre as ondas, pelo método de diferenças-em-diferenças (DiD), apontou 157,6 retiradas a mais por mil famílias cadastradas nas capitais da primeira onda. Esse contraste mostra o início da operação, mas não comprova aumento do consumo doméstico de gás.

**Palavras-chave:** Gás do Povo; Auxílio Gás; desigualdade territorial; Cadastro Único; avaliação de políticas públicas.

## 1 Introdução

Entre fevereiro e outubro de 2025, o número de famílias beneficiárias do Auxílio Gás caiu de 5.428.179 para 5.019.842, retração de 7,52%. Poucos meses depois, o novo regime já registrava quase quinze milhões de famílias. A mudança suscita duas perguntas: em quantos municípios se observa essa expansão e em que medida ela aproximou os níveis locais de atendimento?

Uma expansão nacional pode resultar do crescimento de poucas metrópoles. Mesmo quando disseminada, pode beneficiar proporcionalmente mais os municípios de menor alcance inicial sem reduzir a diferença absoluta que os separa dos demais. Para distinguir essas situações, comparam-se os totais nacionais, as trajetórias municipais e a distribuição das taxas de alcance em relação ao Cadastro Único.

A passagem de uma transferência monetária para um vale vinculado à recarga modifica também o significado do registro. No primeiro regime, observa-se o contingente beneficiário da competência de pagamento. No segundo, uma família pode integrar o cadastro de beneficiárias sem receber novo vale naquele mês. O artigo distingue, por isso, o alcance administrativo da utilização e reserva à comparação das capitais uma pergunta mais restrita: o que as datas de concessão permitem inferir sobre a abertura operacional?

"""+part('## 2 Contexto','### 4.2')+"""### 4.2 Comparação nacional e municipal

A base do Auxílio Gás contém 25 competências bimestrais de dezembro de 2021 a dezembro de 2025. Para evitar a sobreposição dos regimes, a linha de base termina em outubro de 2025. Comparam-se abril, junho, agosto e outubro de cada ano, após a fase de expansão nacional de fevereiro e março de 2026. As médias não representam famílias únicas acumuladas no período.

O índice de expansão relativa (IER) divide a média municipal de 2026 pela média de 2025. Exigem-se oito observações e média inicial positiva. São Felipe D’Oeste (RO) e Três Arroios (RS) apresentaram base zero; para Três Arroios também falta abril de 2026. Boa Esperança do Norte (MT) não tem registros nas quatro competências iniciais. Os totais nacionais incluem todos os registros disponíveis; as comparações territoriais mantêm os mesmos 5.568 municípios. A variação regional é a razão entre somas das médias, descontada a unidade, e não a média dos índices municipais.

Como o Cadastro Único não apresenta dados em abril de 2025 na extração utilizada, a taxa de alcance corresponde à média de junho, agosto e outubro, nos dois anos, das razões mensais entre famílias beneficiárias e cadastradas, multiplicadas por cem. Cada município tem o mesmo peso. A taxa não estima a fração de elegíveis atendidos: o cadastro inclui famílias que não satisfazem todos os critérios do programa.

"""+part('### 4.2','## 5 Estratégia').replace('4.3','4.4').replace('4.2','4.3')+"""## 5 Estratégia empírica

### 5.1 Distribuição e trajetória histórica

O Gini e a razão entre os percentis 90 e 10 (P90/P10) medem dispersão relativa. A diferença P90 menos P10 mede distância em pontos percentuais. Uma distribuição pode apresentar queda na razão e aumento na diferença se a base crescer proporcionalmente mais, mas ganhar menos pontos. Recalculam-se as taxas com o cadastro de outubro de 2025 fixo e, em exercício separado, exclui-se alternadamente cada par de meses das contagens.

Uma regressão segmentada por mínimos quadrados descreve a série nacional em milhões de famílias. Incluem-se intercepto, tempo em bimestres centrado em abril de 2026, indicador do novo regime e interação entre ambos. Preserva-se a distância de calendário ao omitir a transição. Utilizam-se 24 pontos anteriores e quatro posteriores, com erros HAC de uma defasagem na sequência observada. Os intervalos são exploratórios: a série posterior é curta, a lacuna separa os segmentos e não existe controle nacional contemporâneo.

### 5.2 Análise complementar das capitais

"""+part('### 5.1','## 6 Resultados').replace('### 5.1','### 5.2.1').replace('### 5.2 Dif','### 5.2.2 Dif').replace('### 5.3','### 5.2.3')+"""## 6 Resultados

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

"""+part('### 6.1','## 7 Discussão').replace('6.1 Suporte','6.4 Capitais: suporte').replace('6.2 Balanceamento','6.5 Balanceamento').replace('6.3 DiD','6.6 DiD').replace('Figura 4','Figura 7').replace('Figura 3','Figura 6').replace('Figura 2','Figura 5')+"""## 7 Discussão

A distinção entre ritmo de crescimento e nível de atendimento altera a leitura regional. Embora o Centro-Oeste lidere a expansão percentual, a média municipal em 2026 foi de 24,38 beneficiárias por cem cadastradas, contra 44,88 no Nordeste. O Norte, com crescimento percentual próximo ao centro-oestino, alcançou 41,81. Uma estratégia de monitoramento orientada apenas pelo crescimento percentual ocultaria diferenças relevantes de alcance remanescente.

O calendário de emissão introduz outra distinção. Entre abril e outubro de 2026, o estoque nacional registrado variou de 14,80 para 14,70 milhões de famílias, enquanto o número de famílias com emissão passou de 206.018 para 9.368.993. Nos mesmos meses, os registros de retirada somaram 152.518 e 5.903.985, respectivamente. Uma retirada pode corresponder a emissão anterior. Dividir esses fluxos no mesmo mês não mede utilização nem permite classificar o saldo como desperdício.

O histórico do Auxílio Gás permite quantificar a escala anterior, mas não informa quantos botijões as famílias compravam com a transferência. O contraste entre capitais descreve a abertura do canal de entrega. Nenhuma das duas estratégias observa diretamente o consumo domiciliar.

"""+part('## 8 Limitações','Por fim, os achados')+"""## 9 Conclusão

A expansão administrativa não se restringiu às capitais ou a poucos municípios populosos. A média aumentou em 99,57% dos municípios comparáveis, e quatro em cada cinco apresentaram crescimento nos quatro pares de meses. A maior contribuição absoluta veio do Nordeste, enquanto o crescimento proporcional mais intenso ocorreu no Centro-Oeste.

A resposta sobre desigualdade depende da medida escolhida. A razão entre os percentis extremos examinados caiu de 13,40 para 2,72, mas a distância entre eles aumentou 1,78 ponto percentual. O resultado persistiu com cadastro fixo. Para o monitoramento da política, recomenda-se publicar conjuntamente nível de atendimento, dispersão relativa e diferença absoluta, evitando que a melhora de uma medida seja tomada como evidência de melhora em todas.

O próximo indicador necessário é a proporção de vales de cada coorte de emissão resgatados até o vencimento, por município de residência e disponibilidade de revendas. Ele permitiria localizar barreiras entre concessão e retirada que a expansão do cadastro, por si só, não revela.

"""+s[s.index('## Declaração'):].replace('Nenhuma referência ou evidência foi incorporada sem verificação nas fontes correspondentes.','')
(a/'ARTIGO_V2.md').write_text(t,encoding='utf8')
for name,exe in [('exportar_artigo_docx.js','node'),('exportar_artigo_pdf.py','python')]:
    f=r/'scripts'/name
    out=f.with_name('v2_'+name)
    out.write_text(f.read_text(encoding='utf-8-sig').replace('ESBOCO_ARTIGO','ARTIGO_V2').replace('uma análise com DAG, escore de propensão e diferenças-em-diferenças','alcance e desigualdade territorial na transição do Auxílio Gás').replace('1.42;','1.30;').replace('16cm','10cm'),encoding='utf8')
    subprocess.run([exe,out],check=True)
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-gpu','--no-pdf-header-footer','--user-data-dir='+tmp,'--print-to-pdf='+str(a/'ARTIGO_V2.pdf'),(a/'ARTIGO_V2.html').as_uri()],check=True,timeout=60)

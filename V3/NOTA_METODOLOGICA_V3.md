# Nota metodológica — revisão V2 → V3

**Questão central:** avaliar a expansão do alcance, a equidade territorial e o desempenho operacional da implantação escalonada do Gás do Povo, mantendo DAG, pareamento e DiD como componentes centrais.

**Mudanças:**

- Separação entre determinantes observáveis da escolha das capitais, efeito pretendido da antecipação e desempenho posterior à segunda onda.
- DAG reformulado com características observadas, confundidores potenciais não medidos, tratamento, mediadores e desfecho. Não se controla por aprendizado institucional ou rede posterior quando o interesse é o efeito total.
- Reprodução dos escores e DiD originais, comparação entre pareamento com/sem reposição, quatro calipers, Mahalanobis e sobreposição com diferentes graus de regularização. O denominador da SMD foi fixado na amostra anterior ao ajuste.
- Ponderação C=10 atinge SMD máximo 0,062, mas concentra pesos; preserva-se C=1 como referência. A população-alvo da sobreposição difere do ATT ideal das dez capitais antecipadas.
- Placebos brutos temporais (cinco estimáveis; uma janela indisponível e substituída), ajuste de Holm, reprodução do placebo ponderado e inclinação prévia, e diagnóstico exploratório de permutação.
- DiD curto reproduzido; DiD adicional de cobertura administrativa harmonizada entre os regimes (ambas as ondas tratadas em 2026) interpretado como diferença descritiva de mudanças.
- Análise de fevereiro a novembro de 2026: métricas de emissão, retirada, alcance, intensidade acumulada e dispersão temporal. São indicadores de desempenho, não eficiência econômica nem taxa de resgate por coorte.
- Índice de Gini da cobertura territorial do programa (GCT): denominação proposta pelo estudo, aplicação do Gini às taxas municipais de alcance. Curvas de Lorenz empíricas e sensibilidade a cadastro fixo; não se confunde com Gini de renda.
- Conclusão reescrita com resultados positivos, nulos ou inconclusivos explicitamente diferenciados. O artigo preserva a interpretação cautelosa das duas modalidades de benefício.

**Escopo não ampliado nesta versão:** novas fontes eleitorais, renda domiciliar e revendas históricas; LAI; identificação de eficiência econômica; desfechos domiciliares. Essas informações exigiriam harmonização e validação adicionais. A ausência dessas variáveis foi tratada como limitação, não como prova de ausência de efeito ou motivação política.

O artigo V3 tem 233 palavras no resumo e usa as referências da versão anterior. Consulte `RELATORIO_VALIDACAO_V3.md` e o notebook para reprodução dos resultados.

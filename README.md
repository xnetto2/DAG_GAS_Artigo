# Ondas de implantação do Gás do Povo

**O atendimento cresceu em 99,57% dos municípios comparáveis. A distância entre eles diminuiu?** Depende da medida. Na transição do Auxílio Gás para o Gás do Povo, as taxas municipais ficaram mais próximas em termos proporcionais, mas a distância em pontos percentuais entre os percentis 90 e 10 aumentou.

[Leia o artigo V3](artigo/ARTIGO_V3.md) · [PDF](artigo/ARTIGO_V3.pdf) · [Word](artigo/ARTIGO_V3.docx) · [HTML](artigo/ARTIGO_V3.html) · [Notebook V3](V3/04_avaliacao_causal_operacional_V3.ipynb) · [Versão anterior](artigo/ARTIGO_V2.md) · [Referências](REFERENCIAS.md)


## Versão 3 — avaliação causal e operacional (30/12/2026)

A V3 amplia os diagnósticos de DAG, pareamento e diferenças-em-diferenças, inclui placebos temporais e permutações exploratórias, e compara o desempenho operacional após a implantação nas 27 capitais. A melhora do balanceamento observado não elimina as ameaças à identificação causal.

- [Artigo em Markdown](artigo/ARTIGO_V3.md) · [PDF](artigo/ARTIGO_V3.pdf) · [Word](artigo/ARTIGO_V3.docx) · [HTML](artigo/ARTIGO_V3.html)
- [Notebook executado](V3/04_avaliacao_causal_operacional_V3.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/xnetto2/DAG_GAS_Artigo/blob/main/V3/04_avaliacao_causal_operacional_V3.ipynb)
- [Instruções de reprodução](V3/README.md) · [Validação](V3/RELATORIO_VALIDACAO_V3.md) · [Nota metodológica](V3/NOTA_METODOLOGICA_V3.md)
- [Scripts](V3/scripts/) · [Tabelas](V3/tabelas/) · [Figuras](V3/figuras/) · [Diagnósticos](V3/diagnosticos/)

A V2 permanece preservada; as seções abaixo descrevem aquela versão.

## O que mudou de 2025 para 2026?

| Indicador | Auxílio Gás (2025) | Gás do Povo (2026) |
|---|---:|---:|
| Famílias beneficiárias por competência, média nacional | 5,22 milhões | 14,81 milhões |
| Alcance médio municipal por 100 famílias do Cadastro Único | 13,40 | 32,96 |
| Gini das taxas municipais | 0,453 | 0,212 |
| Razão entre percentis 90 e 10 | 13,40 | 2,72 |
| Distância entre percentis 90 e 10 | 29,46 p.p. | 31,24 p.p. |

![Percentis das taxas de alcance municipal em 2025 e 2026](outputs/figuras/v2_dispersao.png)

O percentil 10 passou de 2,38 para 18,14 famílias por cem cadastradas. O percentil 90 passou de 31,84 para 49,39. O primeiro cresceu mais proporcionalmente; o segundo ganhou mais pontos. As posições na distribuição podem corresponder a municípios diferentes em cada ano.

- **Contagens:** abril, junho, agosto e outubro de cada ano. São médias de registros, não famílias únicas acumuladas. Dos 5.568 municípios com série completa e base positiva, 5.544 cresceram na média e 4.482 cresceram nos quatro meses. [Três exclusões documentadas](outputs/diagnosticos/v2_exclusoes.csv).
- **Taxas:** junho, agosto e outubro nos dois anos. Abril de 2025 não tinha denominador na extração do Cadastro Único. Cada município tem o mesmo peso. O cadastro não coincide com a população elegível.
- **Regiões:** o Centro-Oeste liderou em crescimento proporcional (+301,72%); o Nordeste, em acréscimo absoluto (4,36 milhões de famílias na média). [Tabela regional](outputs/tabelas/v2_regioes.csv).

## O que se pode atribuir à implantação?

A análise nacional descreve a mudança de escala. A [regressão segmentada](outputs/modelos/v2_segmentada.csv) compara 24 observações anteriores com quatro posteriores, excluindo a transição. A mudança de nível também pode refletir diferenças entre o registro de uma transferência monetária e o de um benefício vinculado à recarga.

Nas 27 capitais, o estudo compara a concessão de novembro de 2025 em dez capitais com a de janeiro de 2026 nas outras dezessete. O grafo causal (DAG) orienta a escolha das variáveis anteriores à concessão. O pareamento por escore de propensão (PSM) reteve apenas dois pares, ainda desequilibrados.

Em análise separada, diferenças-em-diferenças (DiD) com ponderação por sobreposição indicaram um contraste de 157,6 retiradas por mil famílias cadastradas entre outubro e novembro de 2025. Como o programa ainda não operava em outubro, o contraste mede a abertura operacional. **Não demonstra aumento do consumo doméstico de gás.** Registro, emissão e retirada são eventos distintos.

## Como reproduzir a análise nacional

Na raiz do projeto, com Python 3.12 e um ambiente virtual ativo:

```bash
python -m pip install -r requirements.txt
python scripts/notebook_v2.py
```

O segundo comando recria e executa o notebook 03, atualizando os derivados V2. Para preservar a versão recebida, execute em uma cópia de trabalho. Também é possível abrir o notebook em Jupyter e executar as células em ordem. Os notebooks 01 e 02 são de aquisição e não são necessários para esta reprodução.

O processamento parte do CSV municipal do Auxílio Gás e das bases agregadas já consolidadas. Confira as [fontes e chaves](data/metadata/TRANSICAO_V2.md), a [proveniência](data/metadata/PROVENIENCIA.md) e os [critérios de harmonização](research_notes/harmonizacao_indicadores.md). Os microdados de retirada, o banco DuckDB local e os materiais de aula não integram o repositório.

### Como conferir os resultados

1. Verifique se as [diferenças entre somas municipais e totais nacionais](outputs/diagnosticos/v2_diferencas_brasil.csv) são zero.
2. Compare a [síntese](outputs/tabelas/v2_sintese.csv) e a [dispersão com denominadores mensal e fixo](outputs/tabelas/v2_dispersao.csv) com os valores acima.
3. Examine a [exclusão alternada de meses](outputs/diagnosticos/v2_robustez.csv) e as [limitações de identificação](research_notes/limitacoes_identificacao.md).

Os diagnósticos das capitais são anteriores ao notebook 03 e não são recalculados por ele. Consulte o [script específico](scripts/avaliar_psm_did_capitais.py) e a [planilha de diagnóstico](outputs/diagnosticos/viabilidade_psm_did_capitais.xlsx). O texto do artigo e suas exportações são mantidos separadamente da execução estatística.

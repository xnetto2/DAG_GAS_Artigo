# Relatório de validação dos resultados — V3

**Data de execução:** 30/12/2026. **Escopo:** reprodução e extensão computacional da versão 2, a partir dos arquivos existentes em DAG_GAS_Artigo no Google Drive. A validação não constitui auditoria das fontes públicas originais ou confirmação causal da política.

## 1. Bases e integridade

- Painel municipal consolidado `data/processed/painel_municipio_mes.csv.gz`: 334.260 linhas, 5.571 municípios, 60 competências. Nenhuma chave município–competência duplicada.
- 27 arquivos CSV do VIS DATA (`data/raw/mds_visdata/municipios/`): 61.314 registros, códigos de seis dígitos conciliados univocamente aos códigos IBGE do painel; sem duplicidade município–competência após a junção.
- `outputs/diagnosticos/viabilidade_psm_did_capitais.xlsx`: 27 capitais (10 antecipadas e 17 posteriores), covariáveis verificadas contra o painel e escores reestimados com concordância numérica.
- `outputs/tabelas/v2_municipios.csv`: amostra comum de 5.568 municípios reproduzida a partir dos dados das quatro competências equivalentes; três exclusões por base nula/ausente ou incompletude.
- Manifesto de 30 arquivos com nomes, tamanhos e hashes SHA-256 em `diagnosticos/manifesto_fontes_sha256.csv`. O manifesto fixa os bytes efetivamente processados.

O painel registra PIB per capita não nulo somente em 2021. O arquivo econômico até 2023 existente no projeto não corresponde à variável efetivamente usada no PSM original. A V3 preserva a covariável de 2021 para comparabilidade e explicita a defasagem.

## 2. Resultados reproduzidos

| Verificação | Resultado |
|---|---|
| Média nacional em 2025 | 5.222.849,5 |
| Média nacional em 2026 | 14.807.095,75 |
| Expansão nacional | 183,5061% |
| Municípios com expansão | 5.544 / 5.568 (99,57%) |
| Expansão em todos os quatro pares | 4.482 / 5.568 (80,50%) |
| GCT 2025 / 2026 | 0,452802 / 0,212021 |
| GCT independente | Concordância até erro de ponto flutuante; maior diferença da taxa municipal 7,11 × 10⁻¹⁵ p.p. |
| Série segmentada, abril/2026 | Diferença de nível 9,5535 milhões; IC95% aproximado 9,3285–9,7785 |
| DiD original: emissões / retiradas | 221,977962 / 157,621716 por mil CadÚnico |
| Placebo original | −0,705495; p = 0,652921 |
| Inclinação diferencial anterior | −0,088181 por bimestre; p = 0,930068 |

## 3. Análises novas e verificações

| Análise | Resultado | Interpretação |
|---|---|---|
| PSM 0,2, restrição antes da otimização | 3 pares; SMD máximo 1,1696 | Mais pares, balanceamento insatisfatório |
| PSM 0,3 sem reposição | 4 pares; SMD máximo 0,5879 | Ainda insuficiente |
| Mahalanobis + caliper 0,2 | 3 pares; SMD máximo 0,5963 | Ainda insuficiente |
| Sobreposição C=1 | SMD máximo 0,3134; ESS 7,82/10,25 | Referência reproduzida com denominador SMD fixo |
| Sobreposição C=10 | SMD máximo 0,06237; ESS 5,80/6,72 | Cinco covariáveis balanceadas; suporte reduzido (4/10 e 8/17) |
| Placebos temporais | 5 estimáveis, 1 indisponível; menor p Holm = 0,2507 | Não rejeição, não prova de paralelismo |
| Permutação exploratória | 10.000 repetições; fração extrema 0,09739 | Não equivale a p-valor causal de randomização |
| Retiradas comuns (C=10) | 66,07 vs 59,58 por mil, diferença +6,49 | Associação média; primeira onda supera em 5 de 10 meses |
| Cobertura comum (C=10) | 29,30% vs 31,44% | Primeira onda abaixo em todos os 10 meses |
| DiD cobertura harmonizada (C=10) | −2,02 p.p.; IC95% −9,65 a 5,61; p=0,604 | Não há evidência detectável de maior expansão diferencial |
| DiD cobertura com cadastro fixo (C=10) | −2,37 p.p.; p=0,549 | Mesmo sinal; sensibilidade descritiva |

O código executa asserções de integridade, verifica os resultados anteriores e grava as tabelas e os gráficos reais. O script `validar_v3.py` adiciona uma checagem independente de consistência dos artefatos exportados. O arquivo `diagnosticos/checklist_validacao.csv` registra o resultado de cada verificação. `diagnosticos/execucao.log` contém a saída do script, e `diagnosticos/validacao.json` registra as versões e os resultados de controle.

## 4. Decisões metodológicas e ressalvas

1. SMD com denominador original fixo; os valores da V2, calculados com variância pós-ajuste, não são comparáveis diretamente aos novos. Mantém-se o pareamento V2 para comparação e implementa-se maximização da cardinalidade dentro do caliper.
2. O modelo de melhor balanceamento (C=10) foi escolhido pela métrica de covariáveis, não pelo resultado dos desfechos. Há menor suporte e ESS; não se reivindica intercambialidade condicional.
3. O placebo abril–junho de 2025 não é estimável por ausência do CadÚnico em abril; fevereiro–junho é alternativa de duração diferente. Os placebos adicionais usam diferenças brutas e evitam pesos construídos com dados posteriores às datas simuladas. Os placebos históricos não observam o mesmo desfecho do Gás do Povo.
4. O DiD curto reproduz zeros estruturais do novo programa antes da habilitação; não identifica mudança no consumo. O DiD de cobertura entre regimes e os resultados posteriores com ambas as ondas tratadas são contrastes descritivos. Intervalos clusterizados são aproximados; em especial, regressões com poucos pares geraram avisos numéricos de variância de coeficientes auxiliares. As estimativas do termo de interação exportadas são finitas, mas não devem ser usadas como inferência confirmatória.
5. Não foram incorporados dados eleitorais, Gini de renda, custos, rede histórica de revendas ou informação de resgate individual. Não foram feitas solicitações via LAI. Não é possível atribuir a seleção a motivação política ou administrativa específica, nem medir eficiência econômica em sentido estrito.
6. Os resultados são reproduções e extensões a partir de arquivos consolidados e CSVs VIS DATA existentes no projeto. Não foi refeito o download das fontes governamentais, não foram verificadas independentemente as referências bibliográficas herdadas e não foi auditada a geração integral do painel original a partir dos microdados brutos CGU.

## 5. Ambiente e reprodução

Python 3.13.5; pandas 2.2.3; NumPy 2.3.5; SciPy 1.17.0; scikit-learn 1.8.0; statsmodels 0.14.6; Matplotlib 3.10.8; openpyxl 3.1.5. Utilizar `requirements.txt`. A leitura de Parquet não foi necessária: o ambiente não dispunha de pyarrow/fastparquet e foi utilizado o painel CSV compactado e as tabelas originais. Nenhum arquivo de entrada foi alterado.

Execução: `python V3/scripts/avaliacao_v3.py --project . --out V3` e `python V3/scripts/validar_v3.py --root V3`, a partir da pasta DAG_GAS_Artigo. O notebook inclui instruções para Google Colab e exibe os resultados executados. A revisão do autor permanece necessária antes de submissão acadêmica.

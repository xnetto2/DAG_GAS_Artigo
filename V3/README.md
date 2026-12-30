# DAG_GAS_Artigo — Versão 3 (30/12/2026)

Versão autônoma dos resultados, sem sobrescrever V1/V2. O conjunto contém a minuta em Markdown, DOCX e PDF, notebook, scripts, CSVs, figuras e relatório de validação.

## Uso no Google Colab (sem notebook pessoal)

Abra `04_avaliacao_causal_operacional_V3.ipynb` no Colab. Monte o Google Drive e confirme o caminho `/content/drive/MyDrive/DAG_GAS_Artigo`. Os códigos usam o painel CSV compactado, o XLSX dos diagnósticos originais, a tabela municipal V2 e os 27 arquivos estaduais VIS DATA. Não é necessário baixar os dados novamente. As células de leitura dos resultados funcionam com as tabelas já entregues; a célula de execução permite reproduzir tudo.

## Uso no terminal

A partir da pasta DAG_GAS_Artigo:

```bash
python -m pip install -r V3/requirements.txt
python V3/scripts/avaliacao_v3.py --project . --out V3
python V3/scripts/validar_v3.py --root V3
```

Para evitar sobrescrever resultados entregues, utilize `--out V3_reexecucao` e `--root V3_reexecucao`. O script também aceita `--inputs /pasta` com `painel_municipio_mes.csv.gz`, `viabilidade_psm_did_capitais.xlsx`, `v2_municipios.csv` e subpasta `municipios` com os 27 CSVs estaduais. Nenhum arquivo fonte é modificado.

A versão DOCX e PDF é regenerável com `python V3/scripts/exportar_artigo_v3.py --root V3`, com Pandoc e LibreOffice instalados. O Markdown é o texto-base; as imagens estão em `figuras/`.

## Estrutura

- `ARTIGO_V3.md`, `.docx`, `.pdf`: artigo revisado.
- `04_avaliacao_causal_operacional_V3.ipynb`: análise documentada e executada.
- `scripts/`: análise estatística, validação de consistência e exportação.
- `tabelas/`: CSVs com estimativas, covariáveis, pares, placebos, permutações, GCT, análises regional e operacional.
- `figuras/`: nove gráficos e DAG conceitual.
- `diagnosticos/`: hashes das fontes, log, JSON e checklist.
- `RELATORIO_VALIDACAO_V3.md`, `NOTA_METODOLOGICA_V3.md`: decisões, verificações e limitações.

**Limite de interpretação:** as bases permitem descrever o alcance e o desempenho operacional, não estabelecer motivações da seleção, consumo de GLP ou eficiência econômica. As novas análises foram executadas; o autor deve revisar a minuta antes da entrega.

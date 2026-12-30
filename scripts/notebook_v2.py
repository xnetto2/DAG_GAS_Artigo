from pathlib import Path
import nbformat as nb
from nbclient import NotebookClient
r=Path(__file__).resolve().parents[1]
n=nb.v4.new_notebook()
md=nb.v4.new_markdown_cell
code=nb.v4.new_code_cell
n.cells=[md('# Do Auxílio Gás ao Gás do Povo\nExecutar na raiz do projeto. Recria apenas derivados V2. Entradas e conceitos em data/metadata/TRANSICAO_V2.md. Os diagnósticos das capitais são da V1.'),
code("import sys, subprocess, pandas as pd\nfrom IPython.display import Image, display\ndef executar(nome):\n    subprocess.run([sys.executable, '-X','utf8','scripts/'+nome+'.py'],check=True)")]
for s,title in zip('construir_painel_transicao analisar_expansao analisar_heterogeneidade estimar_serie_interrompida avaliar_robustez gerar_figuras_v2'.split(),['Painel e reconciliação nacional','Comparação de quatro competências por ano','Dispersão das taxas em junho, agosto e outubro','Regressão segmentada descritiva, sem controle','Exclusão alternada de competências','Figuras do artigo']):
    n.cells.extend([md('## '+title),code(f"executar('{s}')")])
n.cells.append(code("""for nome in ['historico','regioes','dispersao']:
    display(Image(filename='outputs/figuras/v2_'+nome+'.png',width=740))
d=pd.read_parquet('data/processed/indicadores_expansao.parquet')
assert len(d)==5571 and d.ier.count()==5568
display(d.loc[d.ier.isna()])"""))
n.cells.append(md('A queda da dispersão relativa coexiste com aumento da distância absoluta P90–P10. Beneficiários registrados não equivalem a retiradas.'))
NotebookClient(n,kernel_name='python3',timeout=180).execute(cwd=str(r))
nb.write(n,r/'03_avaliacao_transicao.ipynb')

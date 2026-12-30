from pathlib import Path
import shutil,tempfile,subprocess,datetime,docx,pymupdf
r=Path.cwd()
a=r/'artigo'
g=r/'scripts/artigo_v2.py'
files=[a/('ARTIGO_V2.'+x) for x in ['md','html','docx','pdf']]
md,html,word,pdf=files
old=md.read_text('utf8').split('## Resumo\n\n')[1].split('\n\n')[0]
new="""Este estudo combina indicadores de alcance e desigualdade territorial com métodos de inferência causal para avaliar a transição do Auxílio Gás para o Gás do Povo. Nas 27 capitais, um grafo acíclico direcionado (DAG) orientou a seleção de covariáveis anteriores à implantação. Estimou-se o escore de propensão à concessão antecipada e avaliou-se a comparabilidade das duas ondas por meio do suporte comum e do balanceamento das covariáveis. Apenas seis das dez capitais da primeira onda apresentaram suporte comum, e o pareamento por escore de propensão reteve somente dois pares, sem alcançar equilíbrio satisfatório. Em análise complementar, o modelo de diferenças-em-diferenças (DiD) com ponderação por sobreposição registrou diferenças de 222,0 emissões e 157,6 retiradas por mil famílias do Cadastro Único entre as ondas, de outubro a novembro de 2025. Como o programa ainda não operava em outubro, esses contrastes descrevem a abertura administrativa, sem identificar efeitos causais sobre o consumo de gás. Na comparação nacional de quatro competências equivalentes de 2025 e 2026, a média de famílias beneficiárias passou de 5,22 milhões para 14,81 milhões, com expansão em 5.544 dos 5.568 municípios comparáveis. Nas três competências com dados do Cadastro Único em ambos os anos, o índice de Gini das taxas municipais de alcance caiu de 0,453 para 0,212, enquanto a distância entre os percentis 90 e 10 aumentou de 29,46 para 31,24 pontos percentuais. A expansão foi ampla e acompanhada de menor desigualdade relativa, mas de maior distância absoluta entre esses percentis."""
bk=a/'backup_resumo'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
bk.mkdir(parents=True)
for f in files+[g]:shutil.copy2(f,bk/f.name)
with tempfile.TemporaryDirectory(dir=a) as tmp:
 t=Path(tmp)
 for f in [md,html,g]:
    data=f.read_bytes()
    assert data.count(old.encode())==1,f
    (t/f.name).write_bytes(data.replace(old.encode(),new.encode()))
 d=docx.Document(word)
 p=next(p for p in d.paragraphs if p.text==old)
 p.runs[0].text=new
 for run in p.runs[1:]:run.text=''
 d.save(t/word.name)
 h=(t/html.name).read_text('utf8')
 (t/'render.html').write_text(h.replace('<head>','<head><base href="'+a.as_uri()+'/">'),'utf8')
 subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-gpu','--no-pdf-header-footer','--user-data-dir='+str(t/'profile'),'--print-to-pdf='+str(t/pdf.name),(t/'render.html').as_uri()],check=True,timeout=60)
 with pymupdf.open(t/pdf.name) as z:
    txt=''.join(''.join(p.get_text() for p in z).split())
    print(len(z),sum(len(p.get_images()) for p in z))
    assert ''.join(new.split()) in txt and sum(len(p.get_images()) for p in z)==7
 d=docx.Document(t/word.name)
 assert new in [p.text for p in d.paragraphs] and len(d.inline_shapes)==7
 for f in files+[g]:
    shutil.copyfile(t/f.name,f)
    assert f.read_bytes()==(t/f.name).read_bytes()
 print('OK',bk.name)

"""Exporta ARTIGO_V3.md para DOCX (Pandoc) e PDF (LibreOffice).
Uso: python scripts/exportar_artigo_v3.py --root /caminho/V3
Dependências externas: pandoc, libreoffice. Python: python-docx.
"""
from pathlib import Path
import argparse, subprocess, tempfile
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def make_reference(path):
    with path.open('wb') as f:
        subprocess.run(['pandoc','--print-default-data-file','reference.docx'],stdout=f,check=True)
    d=Document(path)
    for sec in d.sections:
        sec.page_width=Cm(21);sec.page_height=Cm(29.7)
        sec.top_margin=Cm(2.3);sec.bottom_margin=Cm(2.2);sec.left_margin=Cm(2.5);sec.right_margin=Cm(2.5)
        sec.header_distance=Cm(1.0);sec.footer_distance=Cm(1.0)
        foot=sec.footer.paragraphs[0];foot.alignment=WD_ALIGN_PARAGRAPH.CENTER
        run=foot.add_run();r=run._r;fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');r.addnext(fld)
    for s in d.styles:
        if s.type==1:
            s.font.name='Times New Roman';s.font.size=Pt(11.5);s.font.color.rgb=RGBColor(0,0,0)
    for nm in ['Normal','Body Text','First Paragraph','Compact']:
        if nm in d.styles:
            s=d.styles[nm];s.paragraph_format.line_spacing=1.15;s.paragraph_format.space_after=Pt(6);s.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
            s.paragraph_format.widow_control=True
    for nm in ['Title','Subtitle']:
        if nm in d.styles:
            s=d.styles[nm];s.font.size=Pt(17 if nm=='Title' else 12);s.font.bold=(nm=='Title');s.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER;s.paragraph_format.space_before=Pt(0);s.paragraph_format.space_after=Pt(12)
    for n in range(1,10):
        nm=f'Heading {n}'
        if nm in d.styles:
            s=d.styles[nm];s.font.size=Pt(13 if n==1 else 12);s.font.bold=True;s.paragraph_format.space_before=Pt(12);s.paragraph_format.space_after=Pt(5);s.paragraph_format.keep_with_next=True
    for nm in ['Caption','Image Caption','Table Caption']:
        if nm in d.styles:
            s=d.styles[nm];s.font.size=Pt(10);s.font.italic=False;s.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER;s.paragraph_format.space_after=Pt(7);s.paragraph_format.space_before=Pt(4)
    if 'Table' in d.styles:
        d.styles['Table'].font.size=Pt(10)
    d.save(path)


def polish_doc(path):
    d=Document(path)
    for tab in d.tables:
        # Repeated header and no splitting of individual rows.
        if not tab.rows:continue
        for i,row in enumerate(tab.rows):
            trPr=row._tr.get_or_add_trPr(); ns=OxmlElement('w:cantSplit');trPr.append(ns)
            if i==0:
                h=OxmlElement('w:tblHeader');trPr.append(h)
            for cell in row.cells:
                if i==0:
                    tcPr=cell._tc.get_or_add_tcPr();shd=OxmlElement('w:shd');shd.set(qn('w:fill'),'E7EDF0');tcPr.append(shd)
                for p in cell.paragraphs:
                    p.paragraph_format.space_after=Pt(3);p.paragraph_format.space_before=Pt(2);p.paragraph_format.line_spacing=1.05
                    for r in p.runs:
                        r.font.size=Pt(10)
                        if i==0:r.bold=True
    # Keep captions with images or table titles if adjacent.
    for p in d.paragraphs:
        txt=p.text.strip()
        if txt.startswith('Tabela ') and len(txt)<150:p.paragraph_format.keep_with_next=True
        if p._p.xpath('.//w:drawing'):p.paragraph_format.keep_with_next=True
    d.core_properties.title='Avaliação do Programa Gás do Povo: expansão territorial, desempenho operacional e inferência causal na implantação escalonada'
    d.core_properties.subject='Avaliação de políticas públicas, DAG, pareamento e DiD'
    d.core_properties.author='';d.core_properties.last_modified_by=''
    d.save(path)


def main(root, pdf=True):
    root=Path(root).resolve();md=root/'ARTIGO_V3.md';doc=root/'ARTIGO_V3.docx'
    with tempfile.TemporaryDirectory() as td:
        ref=Path(td)/'reference.docx';make_reference(ref)
        subprocess.run(['pandoc',str(md),'--from=markdown','--to=docx','--reference-doc='+str(ref),'--resource-path='+str(root),'-o',str(doc)],check=True,cwd=root)
    polish_doc(doc)
    if pdf:
        with tempfile.TemporaryDirectory() as td:
            subprocess.run(['libreoffice','-env:UserInstallation=file://'+td,'--headless','--convert-to','pdf','--outdir',str(root),str(doc)],check=True)
    print(doc)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',default=str(Path(__file__).resolve().parents[1]));parser.add_argument('--no-pdf',action='store_true');args=parser.parse_args();main(args.root,not args.no_pdf)

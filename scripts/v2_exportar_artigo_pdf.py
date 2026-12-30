"""Converte a minuta Markdown em HTML paginado para posterior impressão em PDF."""

from pathlib import Path

import markdown


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "artigo" / "ARTIGO_V2.md"
OUTPUT = ROOT / "artigo" / "ARTIGO_V2.html"

CSS = r"""
@page { size: A4; margin: 2.3cm 2.1cm 2.2cm 2.4cm; }
html { font-size: 11pt; }
body {
  font-family: "Times New Roman", Georgia, serif;
  line-height: 1.30;
  color: #161616;
  max-width: 17cm;
  margin: 0 auto;
  text-align: justify;
  hyphens: auto;
}
h1 { font-size: 17pt; text-align: center; line-height: 1.2; margin: 0 0 18pt; }
h2 { font-size: 13pt; margin: 18pt 0 8pt; page-break-after: avoid; }
h3 { font-size: 11.5pt; margin: 14pt 0 6pt; page-break-after: avoid; }
p { margin: 0 0 8pt; orphans: 3; widows: 3; }
ul, ol { margin-top: 4pt; margin-bottom: 8pt; }
li { margin-bottom: 3pt; }
strong { font-weight: 700; }
img { display: block; max-width: 100%; max-height: 10cm; margin: 12pt auto 5pt; page-break-inside: avoid; }
p:has(> img) { page-break-inside: avoid; margin-bottom: 3pt; }
pre { font-family: "Courier New", monospace; font-size: 8.5pt; line-height: 1.25;
      border: 1px solid #aaa; background: #f7f7f7; padding: 8pt; white-space: pre-wrap;
      page-break-inside: avoid; }
blockquote { margin: 8pt 0 8pt 18pt; color: #333; }
a { color: #164f78; text-decoration: none; }
.math { text-align: center; font-style: italic; margin: 10pt 0; }
body > p:first-of-type { text-align: center; }
@media print {
  a { color: #161616; }
  h2 { break-after: avoid; }
}
"""


def main() -> None:
    source = SOURCE.read_text(encoding="utf-8")
    math_replacements = {
        "\\[\nATT_{early}=E\\left[Y_{it}(1)-Y_{it}(0)\\mid Early_i=1\\right].\n\\]":
            '<div class="math">ATT<sub>early</sub> = E[Y<sub>it</sub>(1) − Y<sub>it</sub>(0) | Early<sub>i</sub> = 1].</div>',
        "\\[\ne(X_i)=P(Early_i=1\\mid X_i).\n\\]":
            '<div class="math">e(X<sub>i</sub>) = P(Early<sub>i</sub> = 1 | X<sub>i</sub>).</div>',
        "\\[\nY_{it}=\\alpha+\\beta Early_i+\\gamma Post_t+\n\\delta(Early_i\\times Post_t)+\\varepsilon_{it}.\n\\]":
            '<div class="math">Y<sub>it</sub> = α + β Early<sub>i</sub> + γ Post<sub>t</sub> + δ(Early<sub>i</sub> × Post<sub>t</sub>) + ε<sub>it</sub>.</div>',
        "\\(1-e(X_i)\\)": "1 − e(X<sub>i</sub>)",
        "\\(e(X_i)\\)": "e(X<sub>i</sub>)",
        "\\(\\delta\\)": "δ",
        "\\(|SMD|=0{,}10\\)": "|SMD| = 0,10",
    }
    for original, rendered in math_replacements.items():
        source = source.replace(original, rendered)
    body = markdown.markdown(
        source,
        extensions=["extra", "sane_lists"],
        output_format="html5",
    )
    html = f"""<!doctype html>
<html lang="pt-BR">
<head><meta charset="utf-8"><title>Ondas de implantação do Gás do Povo</title>
<style>{CSS}</style></head>
<body>{body}</body></html>"""
    OUTPUT.write_text(html, encoding="utf-8")
    print(OUTPUT)


if __name__ == "__main__":
    main()

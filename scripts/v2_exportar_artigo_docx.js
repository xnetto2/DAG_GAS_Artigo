/* Converte ARTIGO_V2.md em DOCX editável com estilos acadêmicos. */
const fs = require("fs");
const path = require("path");
const {
  AlignmentType, BorderStyle, Document, Footer, HeadingLevel, ImageRun,
  LevelFormat, LineRuleType, Packer, PageNumber, Paragraph, TextRun,
} = require("docx");

const ROOT = path.resolve(__dirname, "..");
const sourcePath = path.join(ROOT, "artigo", "ARTIGO_V2.md");
const outputPath = path.join(ROOT, "artigo", "ARTIGO_V2.docx");

const clean = (s) => s
  .replace(/\[([^\]]+)\]\(([^)]+)\)/g, "$1")
  .replace(/`([^`]+)`/g, "$1")
  .replace(/\*\*([^*]+)\*\*/g, "$1")
  .replace(/\*([^*]+)\*/g, "$1")
  .replace(/<([^>]+)>/g, "$1");

function inlineRuns(text, options = {}) {
  const runs = [];
  const regex = /(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|<https?:\/\/[^>]+>)/g;
  let pos = 0;
  for (const m of text.matchAll(regex)) {
    if (m.index > pos) runs.push(new TextRun({ text: text.slice(pos, m.index), ...options }));
    const token = m[0];
    if (token.startsWith("**")) runs.push(new TextRun({ text: token.slice(2, -2), bold: true, ...options }));
    else if (token.startsWith("*") && token.endsWith("*")) runs.push(new TextRun({ text: token.slice(1, -1), italics: true, ...options }));
    else if (token.startsWith("`")) runs.push(new TextRun({ text: token.slice(1, -1), font: "Courier New", ...options }));
    else if (token.startsWith("[")) runs.push(new TextRun({ text: token.match(/^\[([^\]]+)/)[1], color: "164F78", underline: {}, ...options }));
    else runs.push(new TextRun({ text: token.slice(1, -1), color: "164F78", ...options }));
    pos = m.index + token.length;
  }
  if (pos < text.length) runs.push(new TextRun({ text: text.slice(pos), ...options }));
  return runs.length ? runs : [new TextRun({ text, ...options })];
}

function pngDimensions(buffer) {
  return { width: buffer.readUInt32BE(16), height: buffer.readUInt32BE(20) };
}

function equation(text) {
  const normalized = text
    .replace(/ATT_\{early\}/g, "ATTearly")
    .replace(/Y_\{it\}/g, "Yit")
    .replace(/Early_i/g, "Earlyi")
    .replace(/Post_t/g, "Postt")
    .replace(/X_i/g, "Xi")
    .replace(/\\alpha/g, "α").replace(/\\beta/g, "β").replace(/\\gamma/g, "γ")
    .replace(/\\delta/g, "δ").replace(/\\varepsilon/g, "ε")
    .replace(/\\times/g, "×").replace(/\\mid/g, "|")
    .replace(/\\left|\\right/g, "")
    .replace(/[{}]/g, "");
  return new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 120, after: 120 },
    children: [new TextRun({ text: normalized, italics: true, font: "Cambria Math", size: 22 })],
  });
}

function parseMarkdown(markdown) {
  const lines = markdown.replace(/\r/g, "").split("\n");
  const out = [];
  let paragraph = [];
  let code = [];
  let math = [];
  let inCode = false;
  let inMath = false;

  const flushParagraph = () => {
    if (!paragraph.length) return;
    const text = paragraph.join(" ").trim();
    paragraph = [];
    if (!text) return;
    const caption = /^\*\*Figura \d+/.test(text);
    out.push(new Paragraph({
      alignment: caption ? AlignmentType.CENTER : AlignmentType.JUSTIFIED,
      spacing: { after: 120, line: 340, lineRule: LineRuleType.AUTO },
      keepNext: caption,
      children: inlineRuns(text, { font: "Times New Roman", size: caption ? 19 : 22 }),
    }));
  };

  for (const line of lines) {
    if (line.trim().startsWith("```")) {
      flushParagraph();
      if (inCode) {
        out.push(new Paragraph({
          spacing: { before: 100, after: 140 },
          border: { top: { style: BorderStyle.SINGLE, size: 4, color: "AAAAAA" }, bottom: { style: BorderStyle.SINGLE, size: 4, color: "AAAAAA" }, left: { style: BorderStyle.SINGLE, size: 4, color: "AAAAAA" }, right: { style: BorderStyle.SINGLE, size: 4, color: "AAAAAA" } },
          children: code.flatMap((x, i) => [new TextRun({ text: x, font: "Courier New", size: 17, break: i ? 1 : 0 })]),
        }));
        code = [];
      }
      inCode = !inCode;
      continue;
    }
    if (inCode) { code.push(line); continue; }
    if (line.trim() === "\\[") { flushParagraph(); inMath = true; math = []; continue; }
    if (line.trim() === "\\]") { out.push(equation(math.join(" "))); inMath = false; continue; }
    if (inMath) { math.push(line.trim()); continue; }

    const image = line.match(/^!\[([^\]]*)\]\(([^)]+)\)$/);
    if (image) {
      flushParagraph();
      const imgPath = path.resolve(path.dirname(sourcePath), image[2]);
      const data = fs.readFileSync(imgPath);
      const dim = pngDimensions(data);
      const width = 610;
      const height = Math.round(width * dim.height / dim.width);
      out.push(new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { before: 140, after: 60 },
        children: [new ImageRun({ data, type: "png", transformation: { width, height }, altText: { title: image[1], description: image[1], name: image[1] } })],
      }));
      continue;
    }

    const heading = line.match(/^(#{1,3})\s+(.+)$/);
    if (heading) {
      flushParagraph();
      const level = heading[1].length;
      out.push(new Paragraph({
        text: clean(heading[2]),
        heading: level === 1 ? HeadingLevel.TITLE : level === 2 ? HeadingLevel.HEADING_1 : HeadingLevel.HEADING_2,
        alignment: level === 1 ? AlignmentType.CENTER : AlignmentType.LEFT,
        pageBreakBefore: level === 2 && heading[2] === "Referências",
        keepNext: true,
      }));
      continue;
    }

    const numbered = line.match(/^(\d+)\.\s+(.+)$/);
    if (numbered) {
      flushParagraph();
      out.push(new Paragraph({
        numbering: { reference: "article-numbering", level: 0 },
        spacing: { after: 70, line: 320 },
        children: inlineRuns(numbered[2], { font: "Times New Roman", size: 22 }),
      }));
      continue;
    }

    if (line.startsWith("> ")) {
      flushParagraph();
      out.push(new Paragraph({
        indent: { left: 480 },
        spacing: { before: 100, after: 100 },
        children: inlineRuns(line.slice(2), { font: "Times New Roman", size: 20, italics: true }),
      }));
      continue;
    }

    if (!line.trim()) flushParagraph();
    else paragraph.push(line.trim());
  }
  flushParagraph();
  return out;
}

async function main() {
  const markdown = fs.readFileSync(sourcePath, "utf8");
  const children = parseMarkdown(markdown);
  const doc = new Document({
    creator: "Alexandre",
    title: "Ondas de implantação do Gás do Povo: alcance e desigualdade territorial na transição do Auxílio Gás",
    subject: "Avaliação de políticas públicas e inferência causal",
    language: "pt-BR",
    numbering: {
      config: [{ reference: "article-numbering", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.START, style: { paragraph: { indent: { left: 500, hanging: 250 } } } }] }],
    },
    styles: {
      default: { document: { run: { font: "Times New Roman", size: 22 }, paragraph: { spacing: { line: 340, lineRule: LineRuleType.AUTO } } } },
      paragraphStyles: [
        { id: "Title", name: "Title", basedOn: "Normal", next: "Normal", quickFormat: true, run: { bold: true, font: "Times New Roman", size: 34 }, paragraph: { alignment: AlignmentType.CENTER, spacing: { after: 300 }, outlineLevel: 0 } },
        { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { bold: true, font: "Times New Roman", size: 26 }, paragraph: { spacing: { before: 260, after: 120 }, outlineLevel: 0, keepNext: true } },
        { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { bold: true, font: "Times New Roman", size: 23 }, paragraph: { spacing: { before: 200, after: 100 }, outlineLevel: 1, keepNext: true } },
      ],
    },
    sections: [{
      properties: {
        page: { size: { width: 11906, height: 16838 }, margin: { top: 1304, right: 1191, bottom: 1304, left: 1361 } },
      },
      footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], font: "Times New Roman", size: 18 })] })] }) },
      children,
    }],
  });
  fs.writeFileSync(outputPath, await Packer.toBuffer(doc));
  console.log(outputPath);
}

main().catch((err) => { console.error(err); process.exit(1); });

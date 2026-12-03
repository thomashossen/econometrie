// Rendu KaTeX par lot : entrée JSON [[tex, display], ...] -> sortie JSON [{html}|{error}]
const katex = require('katex');
const fs = require('fs');
const macros = {
  '\\mathds': '\\mathbb{#1}',
  '\\bm': '\\boldsymbol{#1}',
  '\\textsc': '\\text{#1}',
  '\\iddots': '\\cdot\\cdot\\cdot',
  '\\up': '^{#1}',
  '\\lbrack': '[',
  '\\rbrack': ']',
  '\\llbracket': '[\\![',
  '\\rrbracket': ']\\!]',
  '\\ZZLABEL': '',
  '\\P': '\\mathbb{P}',
  '\\epsilon': '\\varepsilon',
  '\\Qm': '\\mathbb{Q}_-', '\\Qms': '\\mathbb{Q}^\\star_-', '\\Qp': '\\mathbb{Q}_+', '\\Qps': '\\mathbb{Q}^\\star_+', '\\Qs': '\\mathbb{Q}^\\star',
  '\\Zm': '\\mathbb{Z}_-', '\\Zms': '\\mathbb{Z}^\\star_-', '\\Zp': '\\mathbb{Z}_+', '\\Zps': '\\mathbb{Z}^\\star_+', '\\Zs': '\\mathbb{Z}^\\star',
  '\\Arccos': '\\mathop{\\mathrm{arccos}}\\nolimits', '\\Arcsin': '\\mathop{\\mathrm{arcsin}}\\nolimits', '\\Arctan': '\\mathop{\\mathrm{arctan}}\\nolimits',
  '\\Argch': '\\mathop{\\mathrm{argch}}\\nolimits', '\\Argsh': '\\mathop{\\mathrm{argsh}}\\nolimits', '\\Argth': '\\mathop{\\mathrm{argth}}\\nolimits',
  '\\cotan': '\\mathop{\\mathrm{cotan}}\\nolimits', '\\tanh': '\\mathop{\\mathrm{th}}\\nolimits', '\\jj': '\\mathrm{j}', '\\ppcm': '\\mathop{\\text{ppcm}}\\nolimits',
  '\\Re': '\\mathfrak{R}\\mathrm{e}', '\\Im': '\\mathfrak{I}\\mathrm{m}',
  '\\encercle': '\\text{(}\\textbf{#1}\\text{)}',
};
const list = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = list.map(([tex, display]) => {
  try {
    const html = katex.renderToString(tex, { displayMode: !!display, macros: { ...macros }, throwOnError: true, strict: 'ignore', trust: false, output: 'htmlAndMathml' });
    return { html };
  } catch (e) {
    return { error: String(e.message || e).slice(0, 300) };
  }
});
fs.writeFileSync(process.argv[3], JSON.stringify(out));

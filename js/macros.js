// Macro của tài liệu TeX (suy ra từ cách dùng vì tệp gốc không kèm preamble).
var TEX_MACROS = {
  '\\R': '\\mathbb{R}', '\\Z': '\\mathbb{Z}', '\\N': '\\mathbb{N}', '\\Q': '\\mathbb{Q}', '\\C': '\\mathbb{C}',
  '\\vt': '\\overrightarrow{#1}', '\\vc': '\\text{vectơ}', '\\tg': '\\Delta', '\\goc': '\\widehat{#1}', '\\ssong': '\\parallel',
  '\\nh': '\\int', '\\tp': '\\int', '\\mau': '', '\\hfill': '\\qquad',
  '\\he': '\\left\\{\\begin{array}{l}#1\\end{array}\\right.',
  '\\hoac': '\\left[\\begin{array}{l}#1\\end{array}\\right.'
};
if (typeof module !== 'undefined') module.exports = TEX_MACROS;

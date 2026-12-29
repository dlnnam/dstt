// Hiển thị công thức bằng KaTeX. Thêm macro riêng của bạn vào macros.
(function () {
  if (!window.renderMathInElement) return;
  var envs = ['equation', 'equation*', 'align', 'align*', 'gather', 'gather*', 'CD'];
  var delimiters = [
    { left: '$$', right: '$$', display: true },
    { left: '\\[', right: '\\]', display: true },
    { left: '\\(', right: '\\)', display: false },
    { left: '$', right: '$', display: false }
  ].concat(envs.map(function (e) {
    return { left: '\\begin{' + e + '}', right: '\\end{' + e + '}', display: true };
  }));
  var macros = Object.assign({}, window.TEX_MACROS);
  renderMathInElement(document.body, {
    delimiters: delimiters,
    macros: macros,
    throwOnError: false,
    ignoredClasses: ['no-math']
  });
})();

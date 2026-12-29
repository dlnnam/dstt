// Kiểm tra mọi công thức bằng KaTeX (node tools/check.js, cần: npm i katex@0.16.11)
const fs = require('fs'), path = require('path');
const katex = require(path.resolve('build/node_modules/katex'));
const macros = require(path.resolve('assets/js/macros.js'));
let n = 0; const bad = [];
for (const f of fs.readdirSync('bai-hoc')) {
  const s = fs.readFileSync('bai-hoc/' + f, 'utf8').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
  for (const m of s.matchAll(/class="math (inline|display)">\\[([]([\s\S]*?)\\[)\]]<\/span>/g)) {
    n++;
    try { katex.renderToString(m[2], { displayMode: m[1] === 'display', throwOnError: true, strict: false, macros: { ...macros } }); }
    catch (e) { bad.push(f + ' :: ' + e.message.slice(0, 110)); }
  }
}
console.log(n, 'công thức,', bad.length, 'lỗi'); console.log(bad.slice(0, 15).join('\n'));
fs.writeFileSync('build/loi-cong-thuc.txt', bad.join('\n'));

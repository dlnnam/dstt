#!/usr/bin/env python3
"""Chuyển nguon/*.tex -> bai-hoc/*.html (Jekyll) + assets/hinh/*.svg. Chạy từ thư mục gốc."""
import re, glob, json, os, subprocess, collections, unicodedata, html, pathlib
GRADE = {10: ["Mệnh đề và tập hợp","Hàm số, đồ thị","Hệ thức lượng","Vectơ trong mặt phẳng","toạ độ trong mặt phẳng","Đại số tổ hợp"],
         11: ["lượng giác","song song","Dãy số","vuông góc","Giới hạn","Hàm số mũ","Đạo hàm và ý nghĩa"],
         12: ["Ứng dụng đạo hàm","Nguyên hàm","Vectơ trong không gian","toạ độ trong không gian"]}
BOXES = "dn dl hqua tinhchat chuy nxet vidu bt".split()

def group(s, i):
    """s[i:] bắt đầu (sau khoảng trắng) bằng {...}: trả (nội dung, vị trí sau '}')."""
    i = s.index('{', i); d = 0
    for m in re.finditer(r'\\.|[{}]', s[i:], re.S):
        d += {'{': 1, '}': -1}.get(m[0], 0)
        if d == 0: return s[i+1:i+m.start()], i+m.end()
    raise ValueError('thiếu }: ' + s[i:i+80])

def macro(s, name, n, fn):
    pat = re.compile(r'\\%s(?![a-zA-Z])' % name)
    while (m := pat.search(s)):
        j, args = m.end(), []
        for _ in range(n): a, j = group(s, j); args.append(a)
        s = s[:m.start()] + fn(*args) + s[j:]
    return s

src = {f: re.sub(r'(?<!\\)%.*', '', open(f, encoding='utf-8-sig').read().replace('\r', '')) for f in glob.glob('nguon/*.tex')}
figs, defs = [], []

def prep(s):
    for m in list(re.finditer(r'\\newcommand\{\\chay\}', s))[::-1]:
        body, j = group(s, m.end()); defs.append(r'\newcommand{\chay}{%s}' % body); s = s[:m.start()] + s[j:]
    for m in list(re.finditer(r'\\newcommand\\(GoldenRatio|Side|Sqrtwo)\b', s))[::-1]:
        body, j = group(s, m.end()); defs.append(r'\newcommand\%s{%s}' % (m[1], body)); s = s[:m.start()] + s[j:]
    s = re.sub(r'(\\begin\{(?:enumerate|itemize|description)\})\[[^\]]*\]', r'\1', s)
    s = macro(s, 'multirow', 3, lambda a, b, c: c)
    s = re.sub(r'\\vspace\*?\{[^}]*\}', ' ', s)
    s = re.sub(r'\\label\{(\d+)\}', r'\\tag{\1}', s); s = re.sub(r'\\eqref\{(\d+)\}', r'(\1)', s)
    s = re.sub(r'\\begin\{multicols\}\{\d+\}', r'\\begin{multicols}', s)
    def cols(spec):
        return 'c' * len(re.findall(r'[mpbclr]', re.sub(r'>\{(?:[^{}]|\{[^{}]*\})*\}|\{[^{}]*\}', '', spec)))
    def tab(t):
        out, i = '', 0
        for m in re.finditer(r'\\begin\{tabular\}|\\multicolumn\{\d+\}', t):
            spec, j = group(t, m.end()); out += t[i:m.end()] + '{%s}' % cols(spec); i = j
        return out + t[i:]
    s = tab(s)
    s = s.replace(r'\begin{description}', r'\begin{itemize}').replace(r'\end{description}', r'\end{itemize}')
    s = re.sub(r'\\item\s*\[([^\]]*)\]', r'\\item {\1} ', s)
    def fig(body): figs.append(body); return r'\includegraphics{F%d}' % len(figs)
    s = macro(s, 'hve', 1, lambda b: fig(r'\begin{tikzpicture}' + b + r'\end{tikzpicture}'))
    s = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', lambda m: fig(m[0]), s, flags=re.S)
    s = macro(s, 'loigiai', 1, lambda b: '\n\\begin{loigiai}\n%s\n\\end{loigiai}\n' % b)
    s = macro(s, 'cau', 1, lambda b: '\n\\begin{cau}\n%s\n\\end{cau}\n' % b)
    for n in ('chiac', 'chiad'): s = macro(s, n, 2, lambda a, b: a + '\n\n' + b)
    s = macro(s, 'renewcommand\\arraystretch', 1, lambda a: '') if False else re.sub(r'\\renewcommand\\arraystretch\{[^}]*\}|\\setlength\\arrayrulewidth\{[^}]*\}|\\fontsize\{[^}]*\}\{[^}]*\}\\selectfont', '', s)
    s = re.sub(r'\\begin\{minipage\}(\[[^\]]*\])*\{[^}]*\}', r'\\begin{minipage}', s)
    s = s.replace(r'\begin{proof}', r'\begin{chungminh}').replace(r'\end{proof}', r'\end{chungminh}')
    s = re.sub(r'\\(bddoan|hetdoan|btap|hetbt|luidong|vs|mau|newpage|newcolumn)(?![a-zA-Z])', ' ', s)
    s = re.sub(r'\\tl(?![a-zA-Z])', '', s)
    s = re.sub(r'\\sr(?![a-zA-Z])', '▸ ', s)
    return re.sub(r'\\vc(?![a-zA-Z])', 'vectơ', s)

def slug(t):
    t = unicodedata.normalize('NFD', t.lower().replace('đ', 'd')).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')

chapters = []
for f, s in src.items():
    title, j = group(s, s.index('\\chapter'))
    g, k = next((g, k) for g, keys in GRADE.items() for k, key in enumerate(keys) if key.lower() in title.lower())
    head = prep(s[:s.index('\\chapter')]).strip()
    if head: print('CẢNH BÁO nội dung trước \\chapter:', f, head[:80])
    chapters.append((g, k, title, f, s[j:]))
chapters.sort()

def pandoc(tex):
    r = subprocess.run(['pandoc', '-f', 'latex', '-t', 'html', '--mathjax', '--wrap=none'], input=tex, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr)
    return r.stdout

def words(t):  # từ tiếng Việt có dấu, để đối chiếu nguồn/đích
    return collections.Counter(w for w in re.findall(r'[^\W\d_]+', unicodedata.normalize('NFC', t).lower()) if not w.isascii())

lessons, report, os_ = [], [], os
for d in ('bai-hoc', 'assets/hinh'): os.makedirs(d, exist_ok=True)
chapno = collections.Counter()
for g, _, ctitle, f, body in chapters:
    chapno[g] += 1
    parts = re.split(r'\\section(?![a-zA-Z])', body)
    for n, p in enumerate(parts[1:], 1):
        title, j = group(p, 0)
        tex = prep((parts[0] if n == 1 else '') + p[j:]).replace('\\thesection', str(n))
        out = pandoc(tex)
        title = re.sub(r'\\vc\b', 'vectơ', title).replace('~', ' ')
        ht = pandoc(title).strip()[3:-4]
        name = f'lop-{g}-c{chapno[g]}-b{n}-{slug(re.sub(r"[$].*?[$]", "", title))}'
        out = re.sub(r'<(?:img|embed) src="F(\d+)"[^>]*/>', r'<img class="hinh" loading="lazy" src="{{ "/assets/hinh/h\1.svg" | relative_url }}" alt="Hình \1">', out)
        out = re.sub(r'<div class="loigiai">(.*?)</div>(?=\s*(?:<div class="(?:bt|cau|dn|dl|vidu)|<h\d|$))', r'<details class="env-proof loigiai"><summary>Lời giải (hãy tự làm trước)</summary>\1</details>', out, flags=re.S)
        out = out.replace('<h1', '<h2').replace('</h1>', '</h2>')
        out = '{% raw %}' + out.replace('{{ "/assets', '{% endraw %}{{ "/assets').replace('relative_url }}', 'relative_url }}{% raw %}') + '{% endraw %}'
        fm = dict(layout='post', title=re.sub(r'[$\\]|circ', '', title).replace('^', '°'), grade=g, chapter=chapno[g], chapter_title=ctitle, order=len(lessons), permalink=f'/bai-hoc/{name}/')
        pathlib.Path(f'bai-hoc/{name}.html').write_text('---\n' + ''.join(f'{k}: {json.dumps(v, ensure_ascii=False)}\n' for k, v in fm.items()) + '---\n' + out, encoding='utf-8')
        lessons.append(dict(fm, text=' '.join(html.unescape(re.sub(r'<[^>]+>|\{%.*?%\}|\{\{.*?\}\}', ' ', out)).split())[:20000]))
        plain = re.sub(r'\\(begin|end)\{[^}]*\}(\[[^\]]*\])?|\\(label|ref|eqref)\{[^}]*\}', ' ', tex)
        lost = words(plain) - words(html.unescape(re.sub(r'<[^>]+>', ' ', out)))
        report.append((name, g, {b: len(re.findall(r'class="(?:env-proof )?%s[ "]' % b, out)) - len(re.findall(r'\\begin\{%s\}' % b, tex)) for b in BOXES + ['cau', 'loigiai']}, sum(lost.values()), dict(lost.most_common(6))))
json.dump(lessons, open('assets/bai-hoc.json', 'w'), ensure_ascii=False)

# ---------- Hình vẽ: một tài liệu nhiều trang, mỗi hình một trang ----------
PRE = r'''\documentclass[multi=fig,border=4pt]{standalone}
\usepackage{fontspec,amsmath,amssymb,tikz,tkz-euclide,tkz-tab,graphicx}
\usetikzlibrary{calc,intersections,angles,quotes,patterns,arrows,arrows.meta,shapes,backgrounds,decorations.markings,decorations.pathreplacing}
\definecolor{maudt}{RGB}{20,80,150}\def\maudt{maudt}
\renewcommand\includegraphics[2][]{\fbox{\tiny thiếu ảnh: #2}}
\newcommand\R{\mathbb R}\newcommand\Z{\mathbb Z}\newcommand\N{\mathbb N}
\newcommand\vt[1]{\overrightarrow{#1}}\newcommand\tg{\Delta}\newcommand\goc[1]{\widehat{#1}}\newcommand\ssong{\parallel}
\newcommand\nh{\int}\newcommand\tp{\int}
\newcommand\he[1]{\left\{\begin{array}{l}#1\end{array}\right.}
\newcommand\hoac[1]{\left[\begin{array}{l}#1\end{array}\right.}
\newcommand\mau{\color{maudt}}\newcommand\Q{\mathbb Q}
\pgfdeclarelayer{background}\pgfsetlayers{background,main}
\newcommand\htd{\draw[->,>=stealth](x')--(x) node[below]{$x$};\draw[->,>=stealth](y')--(y) node[left]{$y$};\node[below left] at (0,0){$O$};}
\newcommand\tdx{\draw(\x,2pt)--(\x,-2pt) node[below]{\footnotesize$\x$};}
\newcommand\tdy{\draw(2pt,\y)--(-2pt,\y) node[left]{\footnotesize$\y$};}
'''
os.makedirs('build', exist_ok=True)
doc = PRE + '\n'.join(defs) + r'\newenvironment{fig}{}{}\begin{document}' + ''.join(
    '\n\\typeout{HINH %d}\\begin{fig}%s\\end{fig}' % (i, b) for i, b in enumerate(figs, 1)) + '\n\\end{document}'
pathlib.Path('build/hinh.tex').write_text(doc, encoding='utf-8')
json.dump({'lessons': report, 'figures': len(figs)}, open('build/report.json', 'w'), ensure_ascii=False)
print(len(chapters), 'chương', len(lessons), 'bài', len(figs), 'hình')
print('lệch khối:', {k: v for k in BOXES + ['cau','loigiai'] if (v := sum(r[2][k] for r in report))})
print('từ nghi mất:', sum(r[3] for r in report), sorted([(r[3], r[0], r[4]) for r in report], reverse=True)[:5])

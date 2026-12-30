import re,glob,html,difflib,json
def words(s):
    s=re.sub(r'\$\$.+?\$\$|\\begin\{(equation|align\*|tikzpicture|tikzcd)\}.*?\\end\{\1\}|(?<!\\)\$(?:\\.|[^$\\])+?\$',' ',s,flags=re.S)
    return re.findall(r'[^\W\d_]{2,}',s)
bad={}; math_bad=0; nm=0
for f,n in zip(sorted(glob.glob('tools/nguon/*/*.tex')),sorted(glob.glob('_bai/*.html'))):
    a=re.sub(r'(?<!\\)%.*','',open(f,encoding='utf-8-sig').read()); b=open(n).read().split('---\n',2)[2]
    a2=re.sub(r'\\(chapter|section)\{[^}]*\}|\\(begin|end)\{\w+\}(\[[^\]]*\]|\{\d\})?|\\(label|ref|eqref|color|vspace\*?|hspace\*?|linespread)\{[^}]*\}|\\[A-Za-z]+',' ',a)
    web=html.unescape(re.sub(r'\{\{.*?\}\}|<[a-zA-Z/][^<>]*>',' ',b))
    A,B=words(a2),words(web)
    miss=[A[i1:i2] for op,i1,i2,_,_ in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes() if op in('delete','replace')]
    if miss: bad[n]=miss[:4]
    R=r'\$\$.+?\$\$|\\begin\{(?:equation|align\*)\}.*?\\end\{(?:equation|align\*)\}|(?<!\\)\$(?:\\.|[^$\\])+?\$'
    N=lambda x:re.sub(r'\\begin\{equation\}|\\end\{equation\}|\\label\{[^}]*\}|\\tag\{[^}]*\}|\$\$|\s','',x)
    ws=N(html.unescape(b))
    for m in re.findall(R,re.sub(r'\\begin\{(tikzpicture|tikzcd)\}.*?\\end\{\1\}','',a,flags=re.S),re.S):
        nm+=1
        if N(m) not in ws: math_bad+=1; print('LỆCH',n,m[:80])
print('Tệp lệch chữ:',bad); print('Công thức nguồn:',nm,'không thấy nguyên văn:',math_bad)

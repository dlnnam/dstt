#!/usr/bin/env python3
"""Chuyển TeX trong tools/nguon thành trang Jekyll. Chạy lại: python3 tools/convert.py"""
import re,glob,os,json,html,subprocess,tempfile,shutil
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
NAMES={'dn':('definition','Định nghĩa'),'dl':('theorem','Định lý'),'bode':('lemma','Bổ đề'),'hqua':('corollary','Hệ quả'),'tinhchat':('proposition','Tính chất'),'chuy':('remark','Chú ý'),'vidu':('example','Ví dụ')}
labels={}; dups=[]; stats={'src':{},'web':{}}; figs=[0]

def group(s,i):
    d=0;j=i
    while j<len(s):
        if s[j]=='\\': j+=2; continue
        d+=(s[j]=='{')-(s[j]=='}')
        if d==0: return s[i+1:j],j+1
        j+=1
    raise ValueError(s[i:i+80])

def figure(code):
    figs[0]+=1; n=figs[0]; out=f'assets/img/hinh-{n}.svg'
    with tempfile.TemporaryDirectory() as t:
        open(t+'/f.tex','w').write(r'\documentclass[border=4pt]{standalone}\usepackage{fontspec,amsmath,amssymb,tikz,tkz-euclide,tikz-cd}\usetikzlibrary{calc}\begin{document}'+code+r'\end{document}')
        r=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','f.tex'],cwd=t,capture_output=True)
        if r.returncode:
            if os.path.exists(out): return n
            raise SystemExit(r.stdout[-1500:].decode(errors='ignore'))
        subprocess.run(['pdftocairo','-svg',t+'/f.pdf',out],check=True)
    return n

def convert(src,ch,sec,cnt):
    keep=[]
    def hold(x): keep.append(x); return f'\x01{len(keep)-1}\x02'
    s=re.sub(r'(?<!\\)%.*','',src)
    s=re.sub(r'\\begin\{(tikzpicture|tikzcd)\}.*?\\end\{\1\}',lambda m:hold(f'<img class="hinh" src="{{{{ \'/assets/img/hinh-{figure(m[0])}.svg\' | relative_url }}}}" alt="Hình vẽ: {"sơ đồ toạ độ của ánh xạ tuyến tính" if m[1]=="tikzcd" else "ánh xạ f từ X đến Y"}">'),s,flags=re.S)
    def eq(m):
        body=m[1]; lab=re.search(r'\\label\{([^}]*)\}',body); cnt['eq']+=1; num=f'{ch}.{cnt["eq"]}'; a=''
        if lab:
            if lab[1] in labels: dups.append(lab[1])
            labels[lab[1]]=(cnt['url'],num); a=f'<span id="{lab[1]}"></span>'
        body=re.sub(r'\\label\{[^}]*\}','',body).strip()
        return a+hold('$$'+html.escape(body,False)+f'\\tag{{{num}}}$$')
    s=re.sub(r'\\begin\{equation\}(.*?)\\end\{equation\}',eq,s,flags=re.S)
    s=re.sub(r'\$\$.+?\$\$|\\begin\{align\*\}.*?\\end\{align\*\}|(?<!\\)\$(?:\\.|[^$\\])+?\$',lambda m:hold(html.escape(m[0],False)),s,flags=re.S)
    s=html.escape(s,False)
    s=re.sub(r'\\(chapter|section)\{[^}]*\}','',s)
    s=re.sub(r'\\(?:vspace|hspace)\*?\{[^}]*\}|\\linespread\{[^}]*\}|\\color\{[^}]*\}|\\(?:selectfont|noindent|newpage|itshape|bfseries)(?![A-Za-z])|\\vs(?![A-Za-z])','',s)
    s=re.sub(r'\\tl(?![A-Za-z])\s*','<span class="tl"></span>',s)
    for cmd,tag in (('textit','em'),('textbf','strong'),('underline','u'),('text','span')):
        while (m:=re.search(r'\\%s\s*\{'%cmd,s)):
            body,e=group(s,m.end()-1); s=s[:m.start()]+f'<{tag}>{body}</{tag}>'+s[e:]
    s=re.sub(r'\\subsection\{([^}]*)\}',lambda m:f'<h2>{m[1]}</h2>',s)
    while (m:=re.search(r'\\cau\s*\{',s)):
        body,e=group(s,m.end()-1); cnt['cau']+=1
        for k in re.findall(r'\\label\{([^}]*)\}',body):
            if k in labels: dups.append(k)
            labels[k]=(cnt['url'],str(cnt['cau']))
        body=re.sub(r'\\label\{([^}]*)\}',r'<span id="\1"></span>',body)
        s=s[:m.start()]+f'<li class="bt" id="bt-{cnt["cau"]}" value="{cnt["cau"]}">{body}</li>'+s[e:]
    for k in re.findall(r'\\btap\s*\\label\{([^}]*)\}',s): labels[k]=(cnt['url'],f'{ch}.{sec}')
    s=re.sub(r'\\btap(?![A-Za-z])(?:\s*\\label\{[^}]*\})?',f'<h2 id="bai-tap">Bài tập {ch}.{sec}</h2><ol class="bai-tap">',s)
    s=re.sub(r'\\hetbt(?![A-Za-z])','</ol>',s)
    s=s.replace('\\bddoan','<div class="intro">').replace('\\hetdoan','</div>')
    out=[];stack=[];i=0
    tok=re.compile(r'\\(begin|end)\{(\w+)\}|\\item(?![A-Za-z])')
    while (m:=tok.search(s,i)):
        out.append(s[i:m.start()]); i=m.end()
        opt=''
        if (m[1]!='end') and (o:=re.compile(r'\s*\[').match(s,i)):
            d=0;j=o.end()-1;b=0
            while True:
                c=s[j]; b+=(c=='{')-(c=='}'); 
                if not b: d+=(c=='[')-(c==']')
                if d==0: break
                j+=1
            opt=s[o.end():j];i=j+1
        if not m[1]:
            top=stack[-1]
            if top[1]: out.append('</li>')
            top[1]=True
            if opt: out.append(f'<li class="co-nhan"><strong>{opt.strip()}</strong> ')
            else: out.append('<li>')
            continue
        env=m[2]
        if env=='multicols' and m[1]=='begin': _,i=group(s,s.index('{',i))
        if m[1]=='begin':
            if env in NAMES:
                cls,name=NAMES[env];cnt[env]=cnt.get(env,0)+1;num=f'{ch}.{sec}.{cnt[env]}'
                lab=re.search(r'label=([^,\]]+)',opt);ident=lab[1] if lab else f'{env}-{cnt[env]}'
                if lab:
                    if ident in labels: dups.append(ident)
                    labels[ident]=(cnt['url'],num)
                t=re.search(r'title=(.*?)(?:, label=|$)',opt,re.S)
                head=t[1].replace('\\thetcbcounter',num).replace('~',' ') if t else f'{name} {num}'
                out.append(f'<div class="env env-{cls}" id="{ident}"><p class="env-head">{head}</p>')
            elif env=='proof': out.append('<details class="env env-proof" data-collapsible-proof><summary>Chứng minh</summary>')
            elif env in ('enumerate','itemize','description'):
                st=re.search(r'start=(\d+)',opt); tag='ul' if env!='enumerate' else 'ol'
                cl='alpha' if 'alph' in opt else ('tu-nhan' if env=='description' else '')
                out.append(f'<{tag} class="{cl}"'+(f' start="{st[1]}"' if st else '')+'>'); stack.append([tag,False])
            elif env in ('multicols','center'): out.append(f'<div class="{env}">')
            else: raise SystemExit('Môi trường lạ: '+env)
        else:
            if env in ('enumerate','itemize','description'):
                tag,openli=stack.pop(); out.append(('</li>' if openli else '')+f'</{tag}>')
            elif env=='proof': out.append('<span class="qed">□</span></details>')
            else: out.append('</div>')
    s=''.join(out)+s[i:]
    s=s.replace('\\\\','<br>').replace('~',' ')
    s=re.sub(r'\\(?:eq)?ref\{([^}]*)\}',lambda m:('\x03' if m[0].startswith('\\eq') else '\x04')+m[1]+'\x05',s)
    s=s.replace('\\{','{').replace('\\}','}')
    s=re.sub(r'\n\s*\n','\n<span class="par"></span>\n',s)
    left=re.findall(r'\\[A-Za-z]+',s)
    while '\x01' in s: s=re.sub('\x01(\\d+)\x02',lambda m:keep[int(m[1])],s)
    return s,left

files=sorted(glob.glob('tools/nguon/*/*.tex')); pages=[]; chapters=[]; leftovers=[]; ch=0
for f in files:
    raw=open(f,encoding='utf-8-sig').read(); clean=re.sub(r'(?<!\\)%.*','',raw)
    c=re.search(r'\\chapter\{(.*?)\}',clean)
    if c: ch+=1;sec=0;eqn=0;chapters.append({'so':ch,'ten':c[1]})
    sec+=1
    title=re.search(r'\\section\{(.*?)\}',clean)[1].replace('$\\C$','ℂ')
    url=f'/bai/{ch}-{sec}/'; cnt={'eq':eqn,'cau':0,'url':url}
    body,left=convert(raw,ch,sec,cnt); eqn=cnt['eq']; leftovers+=[(url,x) for x in left]
    for k in list(NAMES)+['proof','tikzpicture','tikzcd']: stats['src'][k]=stats['src'].get(k,0)+clean.count('\\begin{%s}'%k)
    stats['src']['cau']=stats['src'].get('cau',0)+len(re.findall(r'\\cau\{',clean))
    pages.append(dict(ch=ch,sec=sec,title=title,url=url,body=body,ten=chapters[-1]['ten']))
missing=[]
def ref(m,here):
    k=m[2]
    if k not in labels: missing.append(k); return '??'
    u,n=labels[k]; n=f'({n})' if m[1]=='\x03' else n
    href='#'+k if u==here else "{{ '%s' | relative_url }}#%s"%(u,k)
    return f'<a href="{href}">{n}</a>'
index=[]
def plain(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'\{\{.*?\}\}|<[a-z/][^>]*>','',h))).strip()
for i,p in enumerate(pages):
    b=re.sub('([\x03\x04])(.*?)\x05',lambda m:ref(m,p['url']),p['body'])
    for k,(cls,_) in NAMES.items(): stats['web'][k]=stats['web'].get(k,0)+b.count(f'class="env env-{cls}"')
    stats['web']['proof']=stats['web'].get('proof',0)+b.count('<details class="env env-proof"')
    stats['web']['cau']=stats['web'].get('cau',0)+b.count('<li class="bt"')
    prev=pages[i-1]['url'] if i else ''; nxt=pages[i+1]['url'] if i+1<len(pages) else ''
    fm=dict(layout='bai',title=p['title'],chuong=p['ch'],muc=p['sec'],ten_chuong=p['ten'],permalink=p['url'],truoc=prev,sau=nxt)
    open(f"_bai/{p['ch']}-{p['sec']}.html",'w').write('---\n'+''.join(f'{k}: {json.dumps(v,ensure_ascii=False)}\n' for k,v in fm.items())+'---\n'+b+'\n')
    for part in re.split(r'(?=<div class="env |<h2|<li class="bt")',b):
        if (x:=plain(part.replace('<br>',' '))):
            index.append(dict(u=p['url'],o=i,t=f"{p['ch']}.{p['sec']} {p['title']}",bt=int(part.startswith('<li class="bt"')),x=x[:2500]))
json.dump(index,open('assets/search.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(chapters,open('_data/chuong.json','w'),ensure_ascii=False)
stats['web']['tikzpicture']=len(glob.glob('assets/img/hinh-*.svg'))-stats['src']['tikzcd']; stats['web']['tikzcd']=stats['src']['tikzcd']
json.dump(dict(stats=stats,files=len(files),pages=len(pages),chapters=len(chapters),missing=missing,dups=dups,leftovers=leftovers,figs=figs[0]),open('tools/ket-qua.json','w'),ensure_ascii=False,indent=1)

"""Składa index.html z pytań w katalogu pytania/. Użycie: python3 build.py"""
import re,json,html,random,hashlib,glob
def grp(s,i):
    assert s[i]=='{',s; d=0
    for j in range(i,len(s)):
        d+= s[j]=='{'; d-= s[j]=='}'
        if d==0: return s[i+1:j],j+1
    raise ValueError(s)
def r(s):
    o='';i=0
    while i<len(s):
        c=s[i]
        if s.startswith('\\f{',i):
            a,i=grp(s,i+2); b,i=grp(s,i); o+=f'<span class="fr"><span>{r(a)}</span><span>{r(b)}</span></span>'
        elif s.startswith('\\s{',i):
            a,i=grp(s,i+2); o+=f'√<span class="rt">{r(a)}</span>'
        elif c in '^_':
            t='sup' if c=='^' else 'sub'
            if s[i+1]=='{': a,i=grp(s,i+1)
            else: a=s[i+1]; i+=2
            o+=f'<{t}>{r(a)}</{t}>'
        else: o+=html.escape(c,quote=False); i+=1
    return o
qs=[]
for f in sorted(glob.glob('pytania/*.txt')):
    for b in re.split(r'\n\s*\n',open(f,encoding='utf-8').read().strip()):
        L=b.strip().split('\n'); m=re.match(r'# L(\d) (\d+)( \*)?$',L[0]); assert m,L[0]
        ok=[x[2:] for x in L if x.startswith('+ ')]; no=[x[2:] for x in L if x.startswith('- ')]; ex=[x[2:] for x in L if x.startswith('! ')]
        assert len(ok)==1 and len(no)==3 and len(ex)==1 and len(L)==7,b
        assert len(set(ok+no))==4,b
        qs.append(dict(l=int(m[1]),s=int(m[2]),c=bool(m[3]),i=hashlib.sha1(L[1].encode()).hexdigest()[:8],q=r(L[1]),a=[r(x) for x in ok+no],e=r(ex[0])))
core=[q for q in qs if q['c']]; rest=[q for q in qs if not q['c']]
assert len({q['i'] for q in qs})==len(qs),'dwa pytania mają tę samą treść'
def deal(x):
    n=max(1,-(-len(x)//10)); t=[[] for _ in range(n)]
    for i,q in enumerate(x): t[i%n].append(q)
    return t
C=deal(core); T=C+deal(rest)
rnd=random.Random(7); out=[]
for ti,t in enumerate(T):
    rnd.shuffle(t)
    for q in t:
        o=[0,1,2,3]; rnd.shuffle(o); k=o.index(0)
        out.append(dict(i=q['i'],t=ti,l=q['l'],s=q['s'],q=q['q'],a=[q['a'][j] for j in o],k=k,e=q['e']))
tpl=open('szablon.html',encoding='utf-8').read()
open('index.html','w',encoding='utf-8').write(tpl.replace('/*CORE*/',str(len(C))).replace('/*DATA*/',json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')))
print(len(qs),'pytań,',len(T),'testów -> index.html')

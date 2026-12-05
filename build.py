"""Składa index.html z pytań w katalogu pytania/. Użycie: npm install, potem python3 build.py"""
import re, json, random, hashlib, glob, base64, subprocess

qs = []
for f in sorted(glob.glob('pytania/*.txt')):
    for b in re.split(r'\n\s*\n', open(f, encoding='utf-8').read().strip()):
        L = b.strip().split('\n'); m = re.match(r'# L(\d) (\d+)( \*)?$', L[0]); assert m, L[0]
        ok = [x[2:] for x in L if x.startswith('+ ')]; no = [x[2:] for x in L if x.startswith('- ')]; ex = [x[2:] for x in L if x.startswith('! ')]
        assert len(ok) == 1 and len(no) == 3 and len(ex) == 1 and len(L) == 7, b
        assert len(set(ok + no)) == 4, b
        qs.append(dict(l=int(m[1]), s=int(m[2]), c=bool(m[3]), i=hashlib.sha1(L[1].encode()).hexdigest()[:8], p=L[1], q=L[1], a=ok + no, e=ex[0]))
assert len({q['i'] for q in qs}) == len(qs), 'dwa pytania mają tę samą treść'

# Wzory $...$ renderuje KaTeX (render.mjs) już tutaj, więc strona nie uruchamia żadnej biblioteki.
src = [s for q in qs for s in [q['q'], *q['a'], q['e']]]
html = iter(json.loads(subprocess.run(['node', 'render.mjs'], input=json.dumps(src), capture_output=True, text=True, check=True).stdout))
for q in qs:
    q['q'] = next(html); q['a'] = [next(html) for _ in q['a']]; q['e'] = next(html)

core = [q for q in qs if q['c']]; rest = [q for q in qs if not q['c']]
def deal(x):
    n = max(1, -(-len(x) // 10)); t = [[] for _ in range(n)]
    for i, q in enumerate(x): t[i % n].append(q)
    return t
C = deal(core); T = C + deal(rest)
rnd = random.Random(7); out = []
for ti, t in enumerate(T):
    rnd.shuffle(t)
    for q in t:
        o = [0, 1, 2, 3]; rnd.shuffle(o); k = o.index(0)
        out.append(dict(i=q['i'], t=ti, l=q['l'], s=q['s'], q=q['q'], p=q['p'], a=[q['a'][j] for j in o], k=k, e=q['e']))

# Czcionki wklejone w plik, żeby strona działała offline i nie pobierała niczego z zewnątrz.
def data(path): return 'url(data:font/woff2;base64,%s) format("woff2")' % base64.b64encode(open(path, 'rb').read()).decode()
K = 'node_modules/katex/dist/'
katex_css = re.sub(r'@font-face\{[^}]*KaTeX_(Caligraphic|Fraktur|SansSerif|Script|Typewriter)[^}]*\}', '', open(K + 'katex.min.css').read())
katex_css = re.sub(r'src:url\(fonts/([\w-]+)\.woff2\)[^;}]*', lambda m: 'src:' + data(K + 'fonts/' + m[1] + '.woff2'), katex_css)
lm = ''.join("@font-face{font-family:'Latin Modern';font-style:%s;font-weight:%s;font-display:swap;src:%s}" % (st, w, data('node_modules/latex.css/fonts/LM-%s.woff2' % f))
             for f, st, w in [('regular', 'normal', 400), ('italic', 'italic', 400), ('bold', 'normal', 700), ('bold-italic', 'italic', 700)])

tpl = open('szablon.html', encoding='utf-8').read()
page = (tpl.replace('/*FONTS*/', lm + katex_css).replace('/*CORE*/', str(len(C)))
        .replace('/*DATA*/', json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')))
open('index.html', 'w', encoding='utf-8').write(page)
print(len(qs), 'pytań,', len(T), 'testów -> index.html (%d kB)' % (len(page.encode()) // 1024))

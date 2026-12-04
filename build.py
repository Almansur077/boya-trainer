"""Validate data/U*.json and bundle into data.js; bump service-worker cache version."""
import json,glob,re,hashlib,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
units,errs=[],[]
for f in sorted(glob.glob('data/U*.json')):
    try: d=json.load(open(f,encoding='utf-8'))
    except Exception as e: errs.append(f'{f}: {e}'); continue
    for i,q in enumerate(d.get('questions',[])):
        tag=f"U{d.get('unit')} q{i+1}"; t=q.get('type')
        if t=='order':
            if not q.get('tokens') or len(q['tokens'])<2: errs.append(tag+' bad tokens')
        elif t in('pinyin','meaning','fill','twin','reverse'):
            o=q.get('options',[]); a=q.get('answer')
            if not isinstance(a,int) or not 0<=a<len(o) or len(set(o))!=len(o): errs.append(tag+' bad answer/options')
        else: errs.append(tag+' type '+str(t))
    for w in d.get('words',[]):
        if not all(w.get(k) for k in('h','p','ru')): errs.append(f"U{d.get('unit')} word {w}")
    units.append(d)
for e in errs: print('ERR',e)
chars=json.load(open('data/chars.json',encoding='utf-8'))
for c in chars:
    if not(c.get('c') and c.get('p') and c.get('ru')): errs.append(f'char {c}')
sents=[]
for f in sorted(glob.glob('data/S*.json')):
    d=json.load(open(f,encoding='utf-8'))
    for i,x in enumerate(d['sentences']):
        if ''.join(t['w'] for t in x['tokens'])!=x['zh']: errs.append(f'{f} #{i} tokens')
        if not(x.get('ru') and x.get('p')): errs.append(f'{f} #{i} fields')
    sents.append(d)
picks=[]
for f in sorted(glob.glob('data/P*.json')):
    d=json.load(open(f,encoding='utf-8'))
    for i,q in enumerate(d['questions']):
        o=q.get('options',[]);a=q.get('answer')
        if q.get('type')!='pick' or len(o)!=4 or len(set(o))!=4 or not isinstance(a,int) or not 0<=a<4: errs.append(f'{f} #{i} bad pick')
    picks.append(d)
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
js='window.UNITS='+J(units)+';\nwindow.CHARS='+J(chars)+';\nwindow.SENT='+J(sents)+';\nwindow.PICK='+J(picks)+';\n'
open('data.js','w',encoding='utf-8').write(js)
ver=hashlib.md5((js+open('index.html').read()).encode()).hexdigest()[:8]
sw=open('sw.js').read(); open('sw.js','w').write(re.sub(r"var V = 'boya-[^']*';",f"var V = 'boya-{ver}';",sw))
print(sum(len(x['questions']) for x in picks),'picks',len(chars),'chars',sum(len(x['sentences']) for x in sents),'sents',len(units),'units',sum(len(u['words']) for u in units),'words',sum(len(u['questions']) for u in units),'questions',len(js)//1024,'KB',ver)
sys.exit(1 if errs else 0)

"""Clean the brand dataset and group brands by formula, form and release type.

Prices and full compositions in scripts/updates/ replace the ones in the dataset.

Usage: python3 scripts/build_brands.py <updated_indian_medicine_data.csv> scripts/jan-aushadhi.txt data
"""
import csv,sys,re,collections as C,statistics as S,os
src,ja,out=sys.argv[1:4]
r=list(csv.DictReader(open(src,encoding='utf-8-sig')))
SYN={'Paracetamol/Acetaminophen':'Paracetamol','Nicotinamide':'Niacinamide','Levothyroxine':'Thyroxine','Trypsin Chymotrypsin':'Trypsin Chymotrypsin'}
def num(v):
    return f'{v:.6f}'.rstrip('0').rstrip('.')
def strength(s):
    s=s.strip().replace(',','')
    m=re.match(r'^([\d.]+)\s*(mcg|mg|gm|g)(?:/([\d.]*)\s*(ml|gm))?$',s,re.I)
    if m:
        try:v=float(m[1])
        except: return s
        u=m[2].lower(); v=v*1000 if u in('gm','g') else v/1000 if u=='mcg' else v
        if m[4]:
            d=float(m[3] or 1); v/=d
            return (num(v*5)+'mg/5ml') if m[4].lower()=='ml' else num(v)+'mg/gm'
        if v<1: return num(v*1000)+'mcg'
        return num(v)+'mg'
    return re.sub(r'\s+',' ',s)
def comp(s):
    s=s.strip()
    m=re.match(r'^(.*?)\s*\(([^()]*)\)$',s)
    a,b=(m[1].strip(),m[2]) if m else (s,'NA')
    a=re.sub(r'\s+',' ',a); a=SYN.get(a,a)
    return a,strength(b)
FORMS=[('Eye/ear drops',r'eye/ear'),('Eye drops',r'eye drop|ophthalmic|opthalmic'),('Eye ointment',r'eye (oint|gel)'),('Ear drops',r'ear drop'),
('Nasal',r'nasal|nose'),('Inhaler',r'inhal|rotacap|respul|mdi|transcap|nebul|redicap'),('Vaginal/rectal',r'vagin|supposit|rectal|pessar|enema'),
('Injection',r'inject|infusion|syringe|ampoule|\bvial|penfill|cartridge|flexpen|respul'),('Tablet',r'tab'),('Capsule',r'cap'),
('Oral liquid',r'syrup|suspension|oral|expectorant|linctus|liquid|elixir|drop|solution'),('Cream',r'cream'),('Ointment',r'ointment'),('Gel',r'gel'),
('Lotion',r'lotion'),('Shampoo',r'shampoo'),('Soap',r'soap'),('Mouth wash',r'mouth|gargle'),('Powder',r'powder|granule|sachet')]
def form(p,n):
    for t in(p.lower(),n.lower()):
        for f,x in FORMS:
            if re.search(x,t): return f
    return 'Other'
def rel(p,n,f):
    if f not in('Tablet','Capsule'): return ''
    a=p.lower()
    if re.search(r'(tablet|capsule)s? (sr|er|pr|cr|xr|xl|mr|la|tr|od)\b',a) or re.search(r'\b(SR|ER|XR|CR|PR|XL)\b',n): return 'slow-release'
    if re.search(r'\b(dt|dispersible)\b',a) or re.search(r'\bDT\b',n): return 'dispersible'
    if re.search(r'\bmd\b|disinteg|mouth',a) or re.search(r'\bMD\b',n): return 'mouth-dissolving'
    if 'chew' in a: return 'chewable'
    if 'efferv' in a: return 'effervescent'
    if re.search(r'\bdr\b',a): return 'gastro-resistant'
    return ''
def pack(p,f):
    m=re.search(r'of ([\d.]+)\s*(ml|gm|mg)?',p,re.I)
    q=float(m[1]) if m else 1
    u=(m[2] or '').lower() if m else ''
    if f in('Tablet','Capsule') and not u: return q,'tablet' if f=='Tablet' else 'capsule'
    if u in('ml','gm') and q>0: return q,'g' if u=='gm' else 'ml'
    return max(q,1),'pack' if q<=1 else 'piece'
rows=[];sfx=C.Counter();se=C.defaultdict(C.Counter);t=C.Counter()
here=os.path.join(os.path.dirname(os.path.abspath(__file__)),'updates')
load=lambda f:list(csv.DictReader(open(os.path.join(here,f),encoding='utf-8')))
newp={x['id']:x for x in load('prices.csv')};newc={x['id']:x for x in load('compositions.csv')};srcs=load('price-sources.csv');sid={x['key']:i for i,x in enumerate(srcs)}
for x in r:
    p=float(x['price']); 
    if p<=0: t['noprice']+=1; continue
    c1,c2=x['short_composition1'],x['short_composition2']; full=x['salt_composition'].strip()
    n=re.sub(r'\s+',' ',x['name']).strip(); more=False
    if full.count(' + ')+1>2 and full: cs=[comp(c) for c in full.split(' + ')]
    else:
        cs=[comp(c) for c in(c1,c2) if c.strip()]; more=c2.endswith(' ') and c2.strip()!='' and not(full and full.count(' + ')==1)
    if x['id'] in newc: cs=[comp(c) for c in newc[x['id']]['formula'].split(' + ')]; more=False; t['composition filled']+=1
    if len(set(a for a,_ in cs))<len(cs): cs=list(dict.fromkeys(cs))
    cs.sort(); pk=re.sub(r'\s+',' ',x['pack_size_label']).strip(); src=''
    if x['id'] in newp:
        u=newp[x['id']]; p=float(u['price']); src=sid[u['source']]; t['newer price']+=1
        if u['new_pack_quantity']: pk=re.sub(r'of [\d.]+','of '+u['new_pack_quantity'],pk,count=1)
    f=form(pk,n); q,u=pack(pk,f)
    key=(' + '.join(f'{a} ({b})' for a,b in cs)+(' + ?' if more else ''),f,rel(pk,n,f))
    rows.append([key,n,p,x['manufacturer_name'].strip(),pk,q,u,x['Is_discontinued']=='TRUE',src])
    if x['side_effects']: se[' + '.join(a for a,_ in cs)][x['side_effects']]+=1
    t['more']+=more
keys=C.Counter(a[0] for a in rows)
for l in open(ja):
    l=l.strip()
    if not l: continue
    code,gen,cs,f,rl,q,p=l.split('|')
    cs=sorted(comp(c) for c in cs.split(' + ')); key=(' + '.join(f'{a} ({b})' for a,b in cs),f,rl)
    alt=[k for k in keys if k[0]==key[0]]
    if key not in keys: print('JA no exact match',gen,key,[(k[1:],keys[k]) for k in alt])
    rows.append([key,f'Jan Aushadhi {gen}',float(p),'Jan Aushadhi (PMBI, government)',f'pack of {q} {f.lower()}s',float(q),f.lower(),False,sid['JA']])
print(t,len(rows))
g=C.defaultdict(list)
for a in rows:g[a[0]].append(a)
print('groups',len(g),{k:(sum(len(v)>=k for v in g.values()),sum(len(v) for v in g.values() if len(v)>=k)) for k in(1,2,5,10,20,50)})
order=sorted(g,key=lambda k:-len(g[k]))
co={m:i for i,(m,_) in enumerate(C.Counter(a[3] for a in rows).most_common())}
pk={m:i for i,(m,_) in enumerate(C.Counter((a[4],num(a[5]),a[6]) for a in rows).most_common())}
def w(fn,h,it):
    with open(f'{out}/{fn}','w',newline='',encoding='utf-8') as fh:
        z=csv.writer(fh,lineterminator='\n');z.writerow(h);z.writerows(it)
    print(fn,os.path.getsize(f'{out}/{fn}'))
w('companies.csv',['name'],([m] for m in co)); w('packs.csv',['label','quantity','unit'],pk)
gi={k:i for i,k in enumerate(order)}
w('formulas.csv',['formula','form','release'],order)
def rr(ks):
    for k in ks:
        for a in sorted(g[k],key=lambda a:a[1].lower()): yield [a[1],num(a[2]),co[a[3]],pk[(a[4],num(a[5]),a[6])],gi[k],1 if a[7] else '',a[8]]
big=[k for k in order if len(g[k])>=40]
w('brands-common.csv',['name','price','company','pack','formula','discontinued','price_source'],rr(big))
w('brands-more.csv',['name','price','company','pack','formula','discontinued','price_source'],rr(order[len(big):]))
w('price-sources.csv',['title','date','url'],([x['title'],x['date'],x['url']] for x in srcs))
w('side-effects.csv',['ingredients','effects'],((k,v.most_common(1)[0][0]) for k,v in se.items()))
for k in order[:25]:
    v=[a[2]/a[5] for a in g[k]];print(len(v),k,round(min(v),2),round(S.median(v),2),round(max(v),2))
for q in ['Augmentin 625 Duo','Dolo 650','Crocin 650','Pan 40','Pantocid 40','Glycomet-GP 1 ','Telma 40 ','Ascoril LS','Combiflam','Thyronorm 50','Azithral 500 T']:
    for a in [a for a in rows if a[1].startswith(q)][:3]: print(a)

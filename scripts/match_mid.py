"""Fill in ingredients that the brand dataset cut off, using the MID dataset.

MID (Medicines Information Dataset, CC BY 4.0): https://doi.org/10.17632/2vk5khfn6v.3
A brand is filled only when MID has exactly one composition under the same brand name
that contains both ingredients the brand dataset does list, with the same strengths.

Usage: python3 scripts/match_mid.py <updated_indian_medicine_data.csv> <MID.xlsx>
Updates scripts/updates/compositions.csv; rows from company sources are kept.
"""
import collections as C,csv,os,re,sys,zipfile
from xml.etree.ElementTree import iterparse
NS='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def mid(path):
    z=zipfile.ZipFile(path)
    for _,e in iterparse(z.open('xl/worksheets/sheet1.xml')):
        if e.tag==NS+'row':
            c={re.match('[A-Z]+',x.get('r'))[0]:''.join(t.text or '' for t in x.iter(NS+'t')) for x in list(e)[:3]}
            yield c.get('A',''),c.get('C',''); e.clear()
flat=lambda s:re.sub('[^a-z0-9]','',s.lower())
name=lambda s:' '.join(re.findall(r'[a-z]+|\d+(?:\.\d+)?',s.lower()))
def part(c):
    c=re.sub(r'\s+',' ',c.strip()); m=re.match(r'^(.*?)\s*\(([^()]*)\)$',c)
    if not m: return c,'NA'
    return m[1],re.sub(r'\s*million\s*spores',' Million spores',m[2],flags=re.I)
parts=lambda s:[part(c) for c in re.split(r'(?<=\))\s*\+\s*',s.strip()) if c.strip()]
SAME={'nicotinamide':'niacinamide','milkofmagnesia':'magnesiumhydroxide'}
ing=lambda p:SAME.get(flat(p[0]),flat(p[0]))
key=lambda p:(ing(p),p[1].replace(' ','').lower())
def names_only(s):
    """'A+B+C (5mg)' gives one strength for the whole list, so keep the names alone"""
    m=re.match(r'^(.*)\([^()]*\)$',s.strip())
    return [(c.strip(),'NA') for c in m[1].split('+')] if m and '+' in m[1] and not re.search(r'\d\s*(mg|mcg|ml|gm|% ?w)',m[1]) else []
def main(src,xlsx):
    here=os.path.join(os.path.dirname(os.path.abspath(__file__)),'updates','compositions.csv')
    full=C.defaultdict(dict); loose=C.defaultdict(dict)
    for n,c in mid(xlsx):
        p=parts(c)
        if any('+' in a for a,_ in p):
            q=names_only(c)
            if q: loose[name(n)][frozenset(map(ing,q))]=q
        elif len(p)>2: full[name(n)].setdefault(frozenset(map(key,p)),p)
    old={x['id']:x for x in csv.DictReader(open(here,encoding='utf-8'))}; new={}; t=C.Counter()
    for x in csv.DictReader(open(src,encoding='utf-8-sig')):
        if not x['short_composition2'].endswith(' ') or not x['short_composition2'].strip() or x['salt_composition'].strip(): continue
        known=[part(x['short_composition1']),part(x['short_composition2'])]; got=None
        f=[p for s,p in full[name(x['name'])].items() if set(map(key,known))<=s]
        if len(f)==1: got=f[0]; t['full']+=1
        elif not f:
            f=[p for s,p in loose[name(x['name'])].items() if set(map(ing,known))<=s and len(s)>2]
            if len(f)==1:
                st={ing(p):p[1] for p in known}; got=[(a,st.get(ing((a,b)),'NA')) for a,b in f[0]]; t['names only']+=1
        t['cut off']+=1
        o=old.get(x['id'])
        if o and o['source']!='MID':
            # a company source wins, unless it lacks strengths that MID has for the same ingredients
            q=parts(o['formula'])
            if not(got and any(b=='NA' for _,b in q) and set(map(ing,q))==set(map(ing,got)) and all(b!='NA' for _,b in got)): new[x['id']]=o; continue
            t['strength added to a company entry']+=1
        if got: new[x['id']]={'id':x['id'],'name':x['name'],'formula':' + '.join(f'{a} ({b})' for a,b in got),'source':'MID'}
    with open(here,'w',newline='',encoding='utf-8') as fh:
        w=csv.DictWriter(fh,['id','name','formula','source'],lineterminator='\n'); w.writeheader(); w.writerows(new.values())
    print(dict(t),'written',len(new),'company entries kept',sum(v['source']!='MID' for v in new.values()),'of',len(old))
if __name__=='__main__': main(*sys.argv[1:])

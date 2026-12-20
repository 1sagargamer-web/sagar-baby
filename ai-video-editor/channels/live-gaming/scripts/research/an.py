import json,re,statistics as st
raw=json.load(open('chan_raw.json')); names=json.load(open('chnames.json'))
def num(s):
    s=s.replace(',','').strip(); m=re.match(r'^([\d.]+)\s*([KMB]?)',s)
    if not m: return None
    return float(m.group(1))*{'':1,'K':1e3,'M':1e6,'B':1e9}[m.group(2)]
def days(a):
    m=re.match(r'(\d+)\s*(h|d|w|mo|y|min)',a)
    if not m: return None
    n=int(m.group(1)); u=m.group(2); return {'min':0,'h':0,'d':n,'w':n*7,'mo':n*30,'y':n*365}[u]
out=[]
for u,t in raw.items():
    L=[l.strip() for l in t.split('\n') if l.strip()]
    subs=None
    for i,l in enumerate(L[:8]):
        if re.match(r'^[\d.,]+[KM]?$',l) and i>=2: subs=l; break
    try: i0=L.index('Oldest')+1
    except: continue
    vids=[];i=i0
    while i+3<len(L):
        if re.match(r'^(\d+:)?\d+:\d\d$',L[i]):
            d,ti,v,a=L[i:i+4]
            if re.search(r'ago$',a): vids.append((ti,num(v),days(a),d)); i+=4; continue
        i+=1
    if subs is None or len(vids)<5: continue
    vs=[x[1] for x in vids[:14] if x[1]]
    for ti,v,dd,d in vids:
        if dd is None or dd>20 or not v: continue
        others=[x[1] for x in vids if x[1] and x[0]!=ti][:12]
        if len(others)<4: continue
        med=st.median(others)
        out.append(dict(ch=names.get(u,u),url=u,subs=subs,title=ti,views=v,days=dd,avg=med,x=v/med,dur=d))
out.sort(key=lambda r:-r['x'])
json.dump(out,open('outliers.json','w'),indent=1)
for r in out[:40]: print(f"{r['x']:.1f}x | {r['ch'][:22]} | subs {r['subs']} | {r['title'][:48]} | {r['views']:,.0f} | avg {r['avg']:,.0f} | {r['days']}d | {r['dur']}")

import re,json,urllib.parse,subprocess,sys,concurrent.futures as cf
def get(u):
    return subprocess.run(["curl","-s","-m","30","-H","Accept-Language: en-IN","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
def data(h):
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',h); return json.loads(m.group(1)) if m else {}
def walk(o,key):
    if isinstance(o,dict):
        if key in o: yield o[key]
        for v in o.values(): yield from walk(v,key)
    elif isinstance(o,list):
        for v in o: yield from walk(v,key)
def num(s):
    if not s: return None
    s=s.replace(',','').lower()
    m=re.search(r'([\d.]+)\s*(k|m|b|lakh|crore)?',s)
    if not m: return None
    n=float(m.group(1)); u=m.group(2)
    return int(n*{'k':1e3,'m':1e6,'b':1e9,'lakh':1e5,'crore':1e7,None:1}[u])
def age_days(t):
    if not t: return None
    m=re.search(r'(\d+)\s*(second|minute|hour|day|week|month|year)',t)
    if not m: return None
    n=int(m.group(1)); return n*{'second':0,'minute':0,'hour':0,'day':1,'week':7,'month':30,'year':365}[m.group(2)]
queries=sys.argv[1:]
vids={}
def search(q):
    out=[]
    for sp in ("EgIIAw%253D%253D","EgIIBA%253D%253D"):  # this week, this month
        d=data(get("https://www.youtube.com/results?search_query="+urllib.parse.quote(q)+"&sp="+sp))
        for v in walk(d,'videoRenderer'):
            try:
                t=''.join(r['text'] for r in v['title']['runs'])
                ch=v['ownerText']['runs'][0]
                out.append(dict(id=v['videoId'],title=t,channel=ch['text'],cid=ch['navigationEndpoint']['browseEndpoint']['browseId'],
                  views=num(v.get('viewCountText',{}).get('simpleText')),age=age_days(v.get('publishedTimeText',{}).get('simpleText')),
                  agetxt=v.get('publishedTimeText',{}).get('simpleText'),dur=v.get('lengthText',{}).get('simpleText')))
            except Exception: pass
    return out
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(search,queries):
        for v in r: vids[v['id']]=v
cids=sorted({v['cid'] for v in vids.values()})
def chan(c):
    d=data(get(f"https://www.youtube.com/channel/{c}/videos"))
    vs=[num(x.get('viewCountText',{}).get('simpleText')) for x in walk(d,'videoRenderer')]
    vs+= [num(x['viewCountText']['simpleText']) for x in walk(d,'videoRenderer') if False]
    # new layout fallback
    if not vs:
        for x in walk(d,'lockupViewModel'):
            s=json.dumps(x)
            m=re.search(r'"([\d.,]+[KMB]? views)"',s)
            if m: vs.append(num(m.group(1)))
    subs=None
    for x in walk(d,'metadataRows'): pass
    h=json.dumps(d)
    m=re.search(r'(?<![\d.,])([\d]+(?:[.,]\d+)?\s?(?:K|M|B|lakh|crore)?)\s*subscribers',h)
    if m: subs=m.group(1)
    vs=[v for v in vs if v][:12]
    return c,dict(subs=subs,avg=int(sum(vs)/len(vs)) if vs else None,n=len(vs))
info={}
with cf.ThreadPoolExecutor(8) as ex:
    for c,i in ex.map(chan,cids): info[c]=i
rows=[]
for v in vids.values():
    i=info.get(v['cid'],{})
    if v['views'] and v['age'] is not None and v['age']<=20 and i.get('avg'):
        v.update(subs=i['subs'],avg=i['avg'],ratio=v['views']/max(i['avg'],1)); rows.append(v)
rows.sort(key=lambda r:-r['ratio'])
import os
json.dump(rows,open(os.environ.get('OUT','/tmp/rows.json'),'w'))
for r in rows[:40]: print(f"{r['ratio']:.1f}x | {r['title'][:55]} | {r['channel']} | subs {r['subs']} | {r['views']} | avg {r['avg']} | {r['agetxt']} | {r['dur']} | {r['id']}")

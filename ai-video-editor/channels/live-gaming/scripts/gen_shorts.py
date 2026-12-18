#!/usr/bin/env python3
"""python3 gen_shorts.py <obs> <first_index> t1 t2 ...  -> builds projects/ep02-short<N> for each rough start t (recording sec), aligned to speech."""
import sys,json,subprocess,os
OBS=sys.argv[1]; N0=int(sys.argv[2]); ts=[float(x) for x in sys.argv[3:]]
H=os.path.dirname(os.path.abspath(__file__)); PR=os.path.abspath(f"{H}/../projects")
d=json.load(open(f"{OBS}/tr.json"))
BEEPS=json.load(open(f"{PR}/ep02-jason-ghar/plan-full.json"))["beeps"]
SEGS=[(92.2,482.0),(511.4,835.9),(848.6,1215.0)]
for k,t in enumerate(ts):
    n=N0+k
    w=[q for q in d if q['t']>=t]; S=round(w[0]['t']-0.3,2)
    E=S+30
    # end at a word end, 36..50 s after S, followed by a pause
    best=None
    for i,q in enumerate(d):
        if S+36<=q['e']<=S+50:
            nxt=d[i+1]['t'] if i+1<len(d) else q['e']+2
            if nxt-q['e']>=0.5: best=q['e']
    E=round((best if best else S+44)+0.6,2)
    sg=[g for g in SEGS if g[0]<=S<g[1]][0]; assert E<=sg[1]-0.1,(n,'crosses a cut',S,E,sg)
    bp=[b for b in BEEPS if b[0]<E and b[1]>S]
    P=f"{PR}/ep02-short{n}"; os.makedirs(P,exist_ok=True)
    for f in ('hyperframes.json','package.json'): subprocess.run(['cp',f"{PR}/ep02-short1/{f}",P])
    open(f"{P}/meta.json","w").write(json.dumps({"id":f"ep02-short{n}","name":f"ep02-short{n}","createdAt":"2026-12-18T14:00:00.000Z"}))
    subprocess.run(['python3',f"{H}/build_short.py",P,OBS,'--start',str(S),'--end',str(E)]+(['--beep',','.join(f'{a}-{b}' for a,b in bp)] if bp else []),check=True)
    for f in ('_tr.json','_caps.json'):
        try: os.remove(f"{P}/assets/{f}")
        except: pass
    print(n,S,E)

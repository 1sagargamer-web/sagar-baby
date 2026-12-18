#!/usr/bin/env python3
"""EP02 full plan: python3 make_plan_full.py <obs_dir> <project_dir>  -> <project>/plan-full.json
Needs obs2/tr.json (whole transcript) + mic_clean.wav. Beeps are put on abusive-looking words (soft, short)."""
import sys,json,subprocess,os,wave,numpy as np
OBS,PRJ=sys.argv[1],sys.argv[2]; H=os.path.dirname(os.path.abspath(__file__))
SEG=[(0.4,26.3,545.0),(31.3,33.4,570.9)]   # intro: his speech (face) over muted b-roll (display)
segments=[{"disp":[545.0,570.9],"face":[0.4,26.3],"gamevol":0.0},{"disp":[570.9,573.0],"face":[31.3,33.4],"gamevol":0.0},
 {"disp":[33.4,45.3]},{"disp":[56.1,79.5]},{"disp":[92.2,482.0]},{"disp":[511.4,835.9]},{"disp":[848.6,1345.0]}]
for s in segments:
    s.setdefault("face",s["disp"]); s.setdefault("gamevol",0.4)
ranges=",".join(f"{a}-{b}" for a,b in [(0.4,26.3),(31.3,45.3),(56.1,79.5),(92.2,482.0),(511.4,835.9),(848.6,1345.0)])
subprocess.run(["python3",f"{H}/make_captions.py",OBS,f"{PRJ}/captions.json","--ranges",ranges],check=True)
caps=json.load(open(f"{PRJ}/captions.json"))
# abusive-looking words -> soft beep (face/source time)
d=json.load(open(f"{OBS}/tr.json")); beeps=[]
BAD=['बहन','बेहन','बैहन','चुट्ट','चूत','चुत','चोद','मादर','भोस','गांड','लंड','रंडी','हराम','कमीन']
for i,q in enumerate(d):
    w=q['w'].strip('।,.?!- ')
    if any(w.startswith(b) for b in BAD) or (w=='चू' ):
        if any(a<=q['t']<b for a,b in [(0.4,26.3),(31.3,45.3),(56.1,79.5),(92.2,482.0),(511.4,835.9),(848.6,1345.0)]):
            beeps.append([round(q['t']-0.02,2),round(q['e']+0.05 if w!='बहन' else q['e']+0.35,2)])
# merge close beeps
beeps.sort(); m=[]
for b in beeps:
    if m and b[0]<=m[-1][1]+0.3: m[-1][1]=max(m[-1][1],b[1])
    else: m.append(b)
# captions that fall inside a beep are removed
caps=[c for c in caps if not any(c[0]<b[1] and c[1]>b[0] for b in m)]
cards=[{"t":1.2,"d":1.7,"l2":"WELCOME","c2":"y","sfx":["swoosh","short_pluck_hit"]},
 {"t":2.9,"d":2.0,"l2":"GTA 6","c2":"c","sfx":["swoosh","soft_electronic_hit"]},
 {"t":7.9,"d":1.4,"l2":"JAIL!","c2":"r","sfx":["swoosh","low_pluck"]},
 {"t":9.8,"d":1.4,"l2":"POLICE!","c2":"p","sfx":["swoosh",None]},
 {"t":15.8,"d":1.4,"l2":"KHATRA!","c2":"o","sfx":["swoosh",None]},
 {"t":22.8,"d":2.3,"l2":"GO!","c2":"g","sfx":["whoosh_cine","low_hit"]}]
plan={"segments":segments,"intro_cards":cards,"captions":caps,"beeps":m,"popup_at_end":False,"popup_at":[240,720],
 "sfx_extra":[[25.9,"swoosh",0.5],[31.1,"massage",0.6]],
 "outro":{"face":[1344.0,1354.0],"disp":[1344.0,1344.0],"end_screen":20}}
json.dump(plan,open(f"{PRJ}/plan-full.json","w"),ensure_ascii=False)
print(len(caps),"captions;",len(m),"beeps:",m)

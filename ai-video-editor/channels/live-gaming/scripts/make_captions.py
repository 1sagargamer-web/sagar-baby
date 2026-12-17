#!/usr/bin/env python3
"""tr.json (Whisper words, Devanagari) + mic_clean.wav -> one-word Hinglish captions for plan.json.
usage: make_captions.py <obs_dir> <out.json> [--ranges a-b,c-d]   (face/mic source seconds to caption)
Words whose cleaned-mic level is < -38 dB are the game's voices leaking in the mic -> skipped.
Manual fixes: FIX dict below (Devanagari -> Roman) + skip list; always review the printed text."""
import sys,json,wave,numpy as np,os
sys.path.insert(0,os.path.dirname(__file__)); from translit import tl
OBS=sys.argv[1]; OUT=sys.argv[2]
rng=[tuple(map(float,r.split('-'))) for r in (sys.argv[sys.argv.index('--ranges')+1].split(',') if '--ranges' in sys.argv else [])]
FIX=json.load(open(os.path.join(os.path.dirname(__file__),'caption_fix.json'),encoding='utf-8'))
w=wave.open(f'{OBS}/mic_clean.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
def db(a,b):
    s=x[int(a*sr):int(b*sr)]; return 20*np.log10(np.sqrt((s**2).mean())+1e-9) if len(s)>10 else -99
d=json.load(open(f'{OBS}/tr.json'))
words=[]
for i,q in enumerate(d):
    raw=q['w'].strip('।,.?!-—"\' ')
    if not raw or '�' in raw: continue
    if rng and not any(a<=q['t']<b for a,b in rng): continue
    if db(q['t'],q['e'])<-38 or q['p']<0.4: continue
    r=FIX.get(raw)
    if r=="": continue
    if r is None: r=tl(raw)
    words.append([q['t'],q['e'],r,raw])
caps=[]
for i,(t,e,r,raw) in enumerate(words):
    nxt=words[i+1][0] if i+1<len(words) else e+0.5
    end=min(nxt,e+0.4) if nxt-e<0.5 else e+0.3
    end=max(end,t+0.22)
    caps.append([round(t,2),round(end,2),r.upper(),[]])
json.dump(caps,open(OUT,'w'),ensure_ascii=False)
print(len(caps),'words')

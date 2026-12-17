#!/usr/bin/env python3
"""Removes the game sound that leaks into the mic (speakers -> mic) using the clean game track as reference.
Per-block frequency-domain echo cancellation (estimates the room transfer function H(f) and subtracts H*game from the mic).
Sagar's own voice is untouched except for the removed game component.
usage: echo_cancel.py mic.wav game.wav out.wav [--report]    (mono 48 kHz wav files, same start time)"""
import sys, os, numpy as np, wave
from scipy.signal import stft, istft, correlate
def rd(p):
    w=wave.open(p); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768; return x,sr
def wr(p,x,sr):
    w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()); w.close()
mic,sr=rd(sys.argv[1]); game,_=rd(sys.argv[2]); n=min(len(mic),len(game)); mic=mic[:n]; game=game[:n]
# coarse lag (game -> mic) from 16x-decimated envelopes-free raw signals over up to 120 s
seg=slice(0,min(n,sr*120)); d=3
a=mic[seg][::d]; b=game[seg][::d]
cc=correlate(a,b,mode='full',method='fft'); lags=np.arange(-len(b)+1,len(a)); m=np.abs(lags*d)<sr*1.0
lag=int(lags[m][np.argmax(np.abs(cc[m]))]*d)
print('lag mic-vs-game: %d samples (%.1f ms)'%(lag,1000*lag/sr))
g=np.roll(game,lag) if lag else game
if lag>0: g[:lag]=0
elif lag<0: g[lag:]=0
NP,HOP=4096,1024; BLK=sr*20; OV=sr*1
BETA=float(os.environ.get('EC_BETA','0.5')); FLOOR=float(os.environ.get('EC_FLOOR','0.08'))
out=np.zeros(n,np.float32); wsum=np.zeros(n,np.float32)
gg=game  # un-shifted; lag is estimated per block because the two recordings drift (~0.01%)
start=0; cur=lag
while start<n:
    s0=max(0,start-OV); s1=min(n,start+BLK+OV)
    y=mic[s0:s1]
    # per-block lag refinement around previous lag (+-60 ms)
    ref=gg[max(0,s0-sr):s1+sr]
    best=cur; 
    if ref.std()>1e-4 and y.std()>1e-4:
        yy=y[::2]; 
        def shifted(l):
            i0=s0-l
            x=np.zeros(len(y),np.float32); lo=max(0,i0); hi=min(n,i0+len(y))
            if hi>lo: x[lo-i0:hi-i0]=gg[lo:hi]
            return x
        sc=[];ls=list(range(cur-int(sr*0.06),cur+int(sr*0.06)+1,48))
        for l in ls:
            x=shifted(l); sc.append(abs(np.dot(y[::4],x[::4])))
        best=ls[int(np.argmax(sc))]
        # fine search +-48 samples
        ls2=list(range(best-48,best+49,4)); sc2=[abs(np.dot(y[::2],shifted(l)[::2])) for l in ls2]; best=ls2[int(np.argmax(sc2))]
        cur=best
    i0=s0-cur; x=np.zeros(len(y),np.float32); lo=max(0,i0); hi=min(n,i0+len(y))
    if hi>lo: x[lo-i0:hi-i0]=gg[lo:hi]
    f,t,Y=stft(y,fs=sr,nperseg=NP,noverlap=NP-HOP); _,_,X=stft(x,fs=sr,nperseg=NP,noverlap=NP-HOP)
    Sxy=(np.conj(X)*Y).sum(axis=1); Sxx=(np.abs(X)**2).sum(axis=1)+1e-9
    H=(Sxy/Sxx)
    k=np.ones(5)/5; H=np.convolve(H.real,k,'same')+1j*np.convolve(H.imag,k,'same')
    EC=H[:,None]*X
    E=Y-EC
    # residual-echo suppression: where the estimated echo is strong compared with what is left, pull the bin down
    mask=1-BETA*np.abs(EC)**2/(np.abs(E)**2+1e-10); mask=np.clip(mask,FLOOR,1)
    from scipy.ndimage import uniform_filter
    mask=uniform_filter(mask,size=(3,3))
    E=E*mask
    _,e=istft(E,fs=sr,nperseg=NP,noverlap=NP-HOP); e=e[:len(y)]
    if len(e)<len(y): e=np.pad(e,(0,len(y)-len(e)))
    w=np.ones(len(y),np.float32); r=min(OV,len(y)//2)
    if s0>0: w[:r]=np.linspace(0,1,r)
    if s1<n: w[-r:]=np.linspace(1,0,r)
    out[s0:s1]+=e*w; wsum[s0:s1]+=w
    start+=BLK
out/=np.maximum(wsum,1e-6)
wr(sys.argv[3],out,sr)
if '--report' in sys.argv:
    def db(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
    hop=sr//2; k=n//hop; res=[]
    for i in range(k):
        s=slice(i*hop,(i+1)*hop)
        res.append((db(mic[s]),db(game[s]),db(out[s])))
    res=np.array(res); quiet=(res[:,0]<-38)&(res[:,1]>-35)
    print('bleed-only windows: %d; mic level before %.1f dB -> after %.1f dB (reduction %.1f dB)'%(quiet.sum(),res[quiet,0].mean(),res[quiet,2].mean(),(res[quiet,0]-res[quiet,2]).mean()))
    sp=res[:,0]>-30; print('speech windows: %d; level before %.1f after %.1f (change %.1f dB)'%(sp.sum(),res[sp,0].mean(),res[sp,2].mean(),(res[sp,2]-res[sp,0]).mean()))

#!/usr/bin/env python3
"""Cleaner, 'creator-style' synthesized sound effects (no copyright): soft whooshes, low impacts, pops, riser, bell.
Writes sfx/p-*.wav (mono, 48 kHz, peak -3 dBFS). All have 3-5 ms fades so they never click."""
import numpy as np, wave, os
from scipy.signal import butter, sosfilt, sosfilt_zi, fftconvolve
SR=48000; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sfx'); rng=np.random.default_rng(11)
def save(name,x,peak=0.7):
    x=np.asarray(x,np.float64); x=x/ (np.abs(x).max()+1e-9)*peak
    n=len(x); f=int(SR*0.004); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    w=wave.open(os.path.join(OUT,name),'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
def noise(d): return rng.standard_normal(int(SR*d))
def sweep_noise(d,f0,f1,q=1.6,blk=240):
    x=noise(d); y=np.zeros_like(x); n=len(x); zi=None
    for i in range(0,n,blk):
        t=i/n; fc=f0*(f1/f0)**t; lo=max(60,fc/ (1+1/q)); hi=min(SR/2-100,fc*(1+1/q))
        sos=butter(2,[lo,hi],btype='band',fs=SR,output='sos')
        if zi is None or zi.shape!=(sos.shape[0],2): zi=np.zeros((sos.shape[0],2))
        y[i:i+blk],zi=sosfilt(sos,x[i:i+blk],zi=zi)
    return y
def reverb(x,tail=0.5,mix=0.25,lp=5000):
    n=int(SR*tail); ir=rng.standard_normal(n)*np.exp(-np.linspace(0,7,n)); sos=butter(2,lp,'low',fs=SR,output='sos'); ir=sosfilt(sos,ir)
    w=fftconvolve(x,ir)[:len(x)+n]; w/= (np.abs(w).max()+1e-9); xx=np.pad(x,(0,len(w)-len(x))); xx/=np.abs(xx).max()+1e-9
    return (1-mix)*xx+mix*w
def env_swish(n,peak=0.72):
    t=np.linspace(0,1,n); a=np.where(t<peak,(t/peak)**2.2,(1-(t-peak)/(1-peak))**1.6); return a
# whoosh in (rises, lands at ~72% of its length)  /  whoosh out (falls)
d=0.55; x=sweep_noise(d,350,4200)*env_swish(int(SR*d),0.72); save('p-whoosh-in.wav',x)
d=0.40; x=sweep_noise(d,4200,450)*env_swish(int(SR*d),0.30); save('p-whoosh-out.wav',x)
d=0.28; x=sweep_noise(d,500,3000)*env_swish(int(SR*d),0.7); save('p-swish.wav',x)
# impact: sub drop + soft noise thump + tail
def hit(d=0.9,f0=110,f1=42,body=0.30,noise_amt=0.35):
    t=np.arange(int(SR*d))/SR; ph=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t/0.06))/SR
    sub=np.sin(ph)*np.exp(-t/body)
    nz=sosfilt(butter(2,3500,'low',fs=SR,output='sos'),noise(d))*np.exp(-t/0.05)
    kph=2*np.pi*np.cumsum(120+160*np.exp(-t/0.04))/SR; knock=np.sin(kph)*np.exp(-t/0.11)
    x=0.7*sub+1.4*knock+1.2*noise_amt*nz; return reverb(x,0.45,0.10,lp=1200)
save('p-hit.wav',hit()); save('p-hit-big.wav',hit(1.2,130,36,0.45,0.5)); save('p-stamp.wav',hit(0.7,160,60,0.18,0.7))
# pop / tick / click
t=np.arange(int(SR*0.14))/SR; ph=2*np.pi*np.cumsum(700+700*np.exp(-t/0.02))/SR; save('p-pop.wav',np.sin(ph)*np.exp(-t/0.035))
t=np.arange(int(SR*0.07))/SR; x=sosfilt(butter(2,[2500,7000],'band',fs=SR,output='sos'),noise(0.07))*np.exp(-t/0.012); save('p-tick.wav',x)
t=np.arange(int(SR*0.09))/SR; save('p-click.wav',(np.sin(2*np.pi*1800*t)*np.exp(-t/0.012)+0.5*sosfilt(butter(2,[1500,6000],'band',fs=SR,output='sos'),noise(0.09))*np.exp(-t/0.006)))
# riser
d=1.6; x=sosfilt(butter(2,4500,'low',fs=SR,output='sos'),sweep_noise(d,220,3800,1.0))*np.linspace(0,1,int(SR*d))**2.2; save('p-riser.wav',x)
# bell/ding (notification)
d=1.3; t=np.arange(int(SR*d))/SR; x=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/dec) for f,a,dec in [(1318,1,0.5),(2637,0.45,0.3),(3951,0.2,0.18),(1760,0.35,0.4)]); save('p-ding.wav',reverb(x,0.6,0.2))
print('premium sfx written')

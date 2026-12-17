#!/usr/bin/env python3
"""Devanagari -> Roman Hinglish (simple schwa-deletion mapper) + English-word dictionary. Used for subtitle drafts; always reviewed by hand."""
import re
C={'क':'k','ख':'kh','ग':'g','घ':'gh','ङ':'n','च':'ch','छ':'chh','ज':'j','झ':'jh','ञ':'n','ट':'t','ठ':'th','ड':'d','ढ':'dh','ण':'n','त':'t','थ':'th','द':'d','ध':'dh','न':'n','प':'p','फ':'f','ब':'b','भ':'bh','म':'m','य':'y','र':'r','ल':'l','व':'v','श':'sh','ष':'sh','स':'s','ह':'h','क़':'k','ख़':'kh','ग़':'g','ज़':'z','ड़':'r','ढ़':'rh','फ़':'f','य़':'y','ळ':'l'}
V={'अ':'a','आ':'aa','इ':'i','ई':'ee','उ':'u','ऊ':'oo','ऋ':'ri','ए':'e','ऐ':'ai','ओ':'o','औ':'au','ऑ':'o','ऍ':'e'}
M={'ा':'aa','ि':'i','ी':'ee','ु':'u','ू':'oo','े':'e','ै':'ai','ो':'o','ौ':'au','ृ':'ri','ॉ':'o','ॅ':'e'}
def tl(w):
    w=w.replace('क्ष','ksh').replace('ज्ञ','gy')
    # normalise nukta composed forms
    import unicodedata; w=unicodedata.normalize('NFC',w)
    syl=[]  # [cons, vowel or None(inherent)]
    i=0; n=len(w)
    while i<n:
        ch=w[i]
        if ch in V: syl.append(['',V[ch]]); i+=1
        elif ch in C or (ch+ (w[i+1] if i+1<n else '')) in C:
            c=C.get(ch)
            if i+1<n and w[i+1]=='़' and (ch+'़') in C: c=C[ch+'़']; i+=1
            i+=1; vow='a*'
            if i<n and w[i]=='्': vow=''; i+=1
            elif i<n and w[i] in M: vow=M[w[i]]; i+=1
            syl.append([c,vow])
        elif ch in 'ंँ': 
            if syl: syl[-1].append('n')
            i+=1
        elif ch=='ः': 
            if syl: syl[-1].append('h')
            i+=1
        elif ch=='ऽ' or ch=='़': i+=1
        elif ch.isascii(): syl.append([ch,'']); i+=1
        else: i+=1
    # schwa deletion
    k=len(syl)
    for j in range(k-1,-1,-1):
        if syl[j][1]=='a*':
            last = (j==k-1)
            if last and k>1: syl[j][1]=''
            elif last: syl[j][1]='a'
            elif j>0 and syl[j+1][1] not in ('',) and syl[j-1][1] not in ('',):   # medial schwa between two vowel syllables
                syl[j][1]='' if syl[j+1][1]!='a*' else 'a'
            else: syl[j][1]='a'
    out=''.join(s[0]+(s[1] if s[1]!='a*' else 'a')+(s[2] if len(s)>2 else '') for s in syl)
    if len(out)>3 and out.endswith('aa'): out=out[:-1]
    if len(out)>3 and out.endswith('ee'): out=out[:-2]+'i'
    return out
if __name__=='__main__':
    import sys
    for w in sys.argv[1:]: print(w,tl(w))

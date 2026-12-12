"""Phonetic + dot-flip repair. A word matches an observed string if some variant of the string
within a few dot flips SOUNDS like the word under a crude French phonetic key."""
import re, math, json, random, itertools, sys, unicodedata
import numpy as np
from wordfreq import top_n_list, word_frequency
import repair as R
DOT = R.DOT
def phon(w):
    w = re.sub(r'(.)\1+', r'\1', w)
    for a,b in [('eau','o'),('au','o'),('ou','U'),('ph','f'),('ch','S'),('gu(?=[eiy])','g'),('g(?=[eiy])','j'),('qu','k'),('q','k'),
                ('c(?=[eiy])','s'),('c','k'),('x','ks'),('z','s'),('h',''),('y','i'),('w','v'),
                ('ain|ein|in(?![aeiouUn])|im(?![aeiouUm])|un(?![aeiouU])','I'),('an(?![aeiouUn])|en(?![aeiouUn])|am(?![aeiouUm])|em(?![aeiouUm])','A'),
                ('on(?![aeiouUn])|om(?![aeiouUm])','O'),('ai|ei','e'),('er$|ez$|et$','e')]:
        w = re.sub(a,b,w)
    w = re.sub(r'(.)\1+', r'\1', w)
    if len(w)>2: w = re.sub(r'e$','',w)
    if len(w)>3: w = re.sub(r'[stdx]$','',w)
    return w
LEX={}; 
for w in top_n_list('fr', 50000):
    n=R.norm(w)
    if len(n)<2 and n not in 'ay': continue
    LEX[n]=LEX.get(n,0)+word_frequency(w,'fr')
EXACT={w:-math.log(f)+2 for w,f in LEX.items()}
for c in "ldnjsmct": EXACT[c]=-math.log(LEX.get(c,1e-4))+6 if c in LEX else 14
PH={}
for w,f in LEX.items():
    if len(w)>=3:
        k=phon(w)
        if len(k)>=3 and (k not in PH or f>PH[k][1]): PH[k]=(w,f)
def variants(o, maxf):
    idx=[i for i,c in enumerate(o) if c in DOT]
    yield o,0
    for n in range(1,maxf+1):
        for comb in itertools.combinations(idx,n):
            l=list(o)
            for i in comb: l[i]=DOT[l[i]]
            yield ''.join(l),n
_c={}
def cands(o):
    if o in _c: return _c[o]
    best=None; L=len(o); maxf=0 if L<=2 else 1 if L<=4 else 2
    for v,n in variants(o,maxf):
        if v in EXACT:
            c=EXACT[v]+2.5*n
            if best is None or c<best[0]: best=(c,v,n,'')
        if L>=4:
            k=phon(v)
            if k in PH and PH[k][0]!=v and abs(len(PH[k][0])-L)<=2:
                c=-math.log(PH[k][1])+2+2.5*n+2.0
                if best is None or c<best[0]: best=(c,PH[k][0],n,'~')
    _c[o]=best; return best
def seg(S, junk=9.0):
    n=len(S); best=[(0,None)]+[(1e18,None)]*n
    for i in range(n):
        b=best[i][0]
        if S[i] in "2/#*":
            if b+1<best[i+1][0]: best[i+1]=(b+1,(i,S[i],0,'',1))
            continue
        if b+junk<best[i+1][0]: best[i+1]=(b+junk,(i,None,0,'',junk))
        for L in range(1,14):
            if i+L>n or any(ch in "2/#*" for ch in S[i:i+L]): break
            c=cands(S[i:i+L])
            if c and b+c[0]<best[i+L][0]: best[i+L]=(b+c[0],(i,c[1],c[2],c[3],c[0]))
    toks=[]; i=n
    while i:
        j,w,f,m,c=best[i][1]; toks.append((j,i,w,f,m,c)); i=j
    return toks[::-1], best[n][0]
if __name__=="__main__":
    IMG=json.load(open('out/imgtext.json')); S=''.join(IMG); bounds=np.cumsum([len(l) for l in IMG])
    toks,total=seg(S)
    cost=np.zeros(len(S))
    for a,b,w,f,m,c in toks: cost[a:b]=c/(b-a)
    rng=random.Random(4); base=[]
    letters=[c for c in S if c.isalpha()]
    for _ in range(6):
        l=letters[:]; rng.shuffle(l); T=''.join(l); tk,_=seg(T); cc=np.zeros(len(T))
        for a,b,w,f,m,c in tk: cc[a:b]=c/(b-a)
        base+= [cc[i:i+30].mean() for i in range(0,len(T)-30,30)]
    bm,bs=np.mean(base),np.std(base); print("shuffled baseline cost/letter %.2f +- %.2f (30-letter chunks)"%(bm,bs))
    ln=0; out=[[]]
    for a,b,w,f,m,c in toks:
        while a>=bounds[ln]: ln+=1; out.append([])
        obs=S[a:b]; out[-1].append(obs.upper() if w is None else (w if w==obs else "%s%s<%s>"%(m,w,obs)))
    s0=0
    for k,l in enumerate(out):
        e=bounds[k]; z=(cost[s0:e].mean()-bm)/bs; s0=e
        print("%2d [z=%+.1f] %s"%(k+1,z,' '.join(l)))

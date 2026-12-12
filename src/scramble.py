import math, random, collections, itertools, numpy as np, sys
import repair as R
from wordfreq import top_n_list, word_frequency
src=open('grid.py').read(); exec(src[:src.index("CW,GH,LH,BH")])
runof=[r if (r is not None and r<NSOLID) else None for r in runof]   # "unread" = outside the solid readings only
# unread stretches (contiguous, letters only; non-letter marks break a stretch)
st=[]; cur=""
for i,ch in enumerate(S):
    if runof[i] is None and ch.isalpha(): cur+=ch
    else:
        if cur: st.append(cur); cur=""
if cur: st.append(cur)
st=[s for s in st if len(s)>=4]; print(len(st),"unread stretches:",st)
LEX={}
for w in top_n_list('fr',50000):
    n=R.norm(w)
    if len(n)>=2 or n in 'ay': LEX[n]=LEX.get(n,0)+word_frequency(w,'fr')
for w in "paillarder aiguillette onguent couver pigeon pigeons colombe enceinte engrosser engendrer grossesse accoucher cocu cocuage pucelage filtre philtre charme sortilege aimer amour jalousie fiente crotte chienne jument corde ficelle noeud nouer poudre secher piler broyer cendre graisse moelle foie rognon matrice".split(): LEX.setdefault(w,2e-7)
COST={w:-math.log(f)+2 for w,f in LEX.items()}
DOT=R.DOT
def wc(o):
    b=COST.get(o)
    if len(o)>=4:
        for i,c in enumerate(o):
            if c in DOT:
                v=o[:i]+DOT[c]+o[i+1:]
                if v in COST and (b is None or COST[v]+2.5<b): b=COST[v]+2.5
    return b
_m={}
def cost(s):
    if s in _m: return _m[s]
    n=len(s); best=[0]+[1e9]*n
    for i in range(n):
        if best[i]+9<best[i+1]: best[i+1]=best[i]+9
        for L in range(2,min(13,n-i)+1):
            c=wc(s[i:i+L])
            if c is not None and best[i]+c<best[i+L]: best[i+L]=best[i]+c
    _m[s]=best[n]/n; return _m[s]
rng=random.Random(8)
def shuf(s): l=list(s); rng.shuffle(l); return ''.join(l)
def transforms(s):
    out={"reversed":s[::-1]}
    for n in (2,3,4,5,6):
        for off in range(n):
            out["blocks of %d reversed (offset %d)"%(n,off)]=s[:off][::-1]+''.join(s[i:i+n][::-1] for i in range(off,len(s),n))
    h=len(s)//2+len(s)%2
    out["rail: odd then even letters"]=s[::2]+s[1::2]
    out["de-interleave halves"]=''.join(a+b for a,b in itertools.zip_longest(s[:h],s[h:],fillvalue=''))
    return out
print("\nA. Each stretch: is it more French-like reversed or re-ordered than as written?  (cost per letter, lower = more French)")
print("%-44s %7s %7s %8s  %s"%("stretch","as is","reversed","best alt","best alternative, and how it compares with the same search on shuffled letters"))
tot=dict(asis=0,rev=0,n=0)
for s in st:
    a=cost(s); T=transforms(s); r=cost(T["reversed"]); bn,bt=min(T.items(),key=lambda kv:cost(kv[1])); b=cost(bt)
    null=[min(cost(t) for t in transforms(shuf(s)).values()) for _ in range(60)]
    z=(b-np.mean(null))/(np.std(null)+1e-9)
    print("%-44s %7.2f %7.2f %8.2f  %s -> %s (z=%+.1f)"%(s[:44],a,r,b,bn,bt[:30],z)); tot['asis']+=a*len(s); tot['rev']+=r*len(s); tot['n']+=len(s)
print("all stretches pooled: as written %.2f | reversed %.2f | shuffled %.2f"%(tot['asis']/tot['n'],tot['rev']/tot['n'],np.mean([cost(shuf(s)) for s in st for _ in range(20)])))
print("\nB. Anagrams: windows of 5-10 letters whose letters rearrange into a French word")
AN=collections.defaultdict(list)
for w,f in LEX.items():
    if 5<=len(w)<=10 and f>=3e-7: AN[''.join(sorted(w))].append(w)
def hits(text_list,flip=False):
    out=[]
    for s in text_list:
        for L in range(5,11):
            for i in range(len(s)-L+1):
                w=s[i:i+L]; keys=[w]
                if flip: keys+=[w[:j]+DOT[c]+w[j+1:] for j,c in enumerate(w) if c in DOT]
                for k in keys:
                    kk=''.join(sorted(k))
                    if kk in AN and w not in AN[kk]: out.append((w,AN[kk][0],k!=w)); break
    return out
for flip in (False,True):
    h=hits(st,flip); null=[]
    for _ in range(200): null.append(len(hits([shuf(s) for s in st],flip)))
    longh=[x for x in h if len(x[0])>=7]; nl=[]
    for _ in range(200): nl.append(sum(len(x[0])>=7 for x in hits([shuf(s) for s in st],flip)))
    print(" %s: %d windows are anagrams (shuffled letters give %.1f +- %.1f); of 7+ letters: %d (shuffled %.1f +- %.1f)"%("allowing one dot slip" if flip else "exact letters",len(h),np.mean(null),np.std(null),len(longh),np.mean(nl),np.std(nl)))
    seen=set(); show=[]
    for w,a,f in sorted(h,key=lambda x:-len(x[0])):
        if w not in seen: seen.add(w); show.append("%s=%s%s"%(w,a,"*" if f else ""))
    print("   longest:", ', '.join(show[:14]))

"""Do the unread letters work as numbers or pointers into the readable recipe text?"""
import random, numpy as np, sys
import repair as R
from wordfreq import top_n_list, word_frequency
src=open('grid.py').read(); exec(src[:src.index("CW,GH,LH,BH")])
runof=[r if (r is not None and r<NSOLID) else None for r in runof]   # "unread" = outside the solid readings only
A=26
words=top_n_list('fr',30000); f=np.array([word_frequency(w,'fr') for w in words]); f/=f.sum()
g=np.random.default_rng(1); corpus=R.norm(''.join(words[i] for i in g.choice(len(words),size=600000,p=f)))
ix=(np.frombuffer(corpus.encode(),np.uint8)-97).astype(np.int64)
q=np.zeros(A**4); np.add.at(q,((ix[:-3]*A+ix[1:-2])*A+ix[2:-1])*A+ix[3:],1); Q=np.log((q+0.01)/q.sum())
def qs(s):
    s=''.join(c for c in s if c.isalpha())
    if len(s)<8: return -25.0
    p=(np.frombuffer(s.encode(),np.uint8)-97).astype(np.int64); return float(Q[((p[:-3]*A+p[1:-2])*A+p[2:-1])*A+p[3:]].mean())
N=len(S); U=[i for i in range(N) if runof[i] is None and S[i].isalpha()]       # unread positions
READ=''.join(corr[i] for i in range(N) if runof[i] is not None and S[i].isalpha())  # readable text, corrected
READ_RAW=''.join(S[i] for i in range(N) if runof[i] is not None and S[i].isalpha())
ALL=''.join(c for c in S if c.isalpha())
line=[s['line'] for s in sym]; pos=[s['idx'] for s in sym]
grid={(line[i],pos[i]):S[i] for i in range(N)}
linetxt={l:''.join(S[i] for i in range(N) if line[i]==l) for l in range(1,18)}
v=lambda c: ord(c)-96          # a=1 .. z=26
V={}
def reg(name):
    def d(fn): V[name]=fn; return fn
    return d
# --- letters as pointers into text
@reg("pointer: nth letter of the whole text")
def _(u): return ''.join(ALL[v(c)-1] for c in u)
@reg("pointer: nth letter of the readable text")
def _(u): return ''.join(READ[v(c)-1] for c in u)
@reg("pointer: nth letter of the readable text, from its end")
def _(u): return ''.join(READ[-v(c)] for c in u)
@reg("pointer: nth symbol of the same line")
def _(u): return ''.join(linetxt[line[i]][v(c)-1] if v(c)<=len(linetxt[line[i]]) else '' for c,i in zip(u,U))
@reg("pointer: letter n places further on")
def _(u): return ''.join(S[(i+v(c))%N] for c,i in zip(u,U))
@reg("pointer: letter n places back")
def _(u): return ''.join(S[(i-v(c))%N] for c,i in zip(u,U))
@reg("pointer: running count through readable text (cumulative)")
def _(u):
    out=[];p=-1
    for c in u: p=(p+v(c))%len(READ); out.append(READ[p])
    return ''.join(out)
def pairs(u,off,order):
    out=[]
    for a,b in zip(u[off::2],u[off+1::2]):
        k=(v(a),v(b)) if order else (v(b),v(a)); out.append(grid.get(k,''))
    return ''.join(out)
for off in (0,1):
    for order,nm in ((1,"line, position"),(0,"position, line")):
        V["pairs as grid reference (%s), start %d"%(nm,off)]=(lambda u,off=off,order=order: pairs(u,off,order))
# --- letters as numbers combined with the known text
def vig(u,key,sign): return ''.join(chr((ord(c)-97+sign*(ord(key[j%len(key)])-97))%26+97) for j,c in enumerate(u))
V["running key: unread minus readable text"]=lambda u: vig(u,READ,-1)
V["running key: unread plus readable text"]=lambda u: vig(u,READ,+1)
V["running key: readable text minus unread"]=lambda u: ''.join(chr((ord(READ[j])-ord(c))%26+97) for j,c in enumerate(u))
V["running key: unread minus whole text from start"]=lambda u: vig(u,ALL,-1)
def neigh(u,dl,dp,sign):
    out=[]
    for c,i in zip(u,U):
        k=grid.get((line[i]+dl,pos[i]+dp))
        out.append(chr((ord(c)-97+sign*(ord(k)-96))%26+97) if k and k.isalpha() else '')
    return ''.join(out)
V["shift by the letter directly above"]=lambda u: neigh(u,-1,0,-1)
V["shift by the letter directly below"]=lambda u: neigh(u,1,0,-1)
V["add the letter directly above"]=lambda u: neigh(u,-1,0,1)
V["autokey: minus previous unread letter"]=lambda u: ''.join(chr((ord(c)-ord(p))%26+97) for p,c in zip(u,u[1:]))
V["minus own position in line"]=lambda u: ''.join(chr((ord(c)-97-pos[i])%26+97) for c,i in zip(u,U))
V["plus own position in line"]=lambda u: ''.join(chr((ord(c)-97+pos[i])%26+97) for c,i in zip(u,U))
V["minus own line number"]=lambda u: ''.join(chr((ord(c)-97-line[i])%26+97) for c,i in zip(u,U))
KW="labuse levasseur olivier olivierlevasseur pigeon pijon coeur coeurs miel onguent femme homme tresor mahe bourbon seychelles pirate buse forban".split()
def bestkw(u): return max(max(qs(vig(u,k,-1)),qs(vig(u,k,+1))) for k in KW)
def bestcaesar(u): return max(qs(vig(u,chr(97+k),1)) for k in range(1,26))
u0=''.join(S[i] for i in U); rng=random.Random(3)
shufs=[]
for _ in range(300):
    l=list(u0); rng.shuffle(l); shufs.append(''.join(l))
print("unread letters: %d   as written they score %.2f (shuffled: %.2f +- %.2f) -- higher is more French-like\n"%(len(u0),qs(u0),np.mean([qs(s) for s in shufs]),np.std([qs(s) for s in shufs])))
res=[]
for name,fn in V.items():
    sc=qs(fn(u0)); nl=[qs(fn(s)) for s in shufs]; res.append(((sc-np.mean(nl))/(np.std(nl)+1e-9),sc,name,fn(u0)[:38]))
sc=bestkw(u0); nl=[bestkw(s) for s in shufs[:100]]; res.append(((sc-np.mean(nl))/np.std(nl),sc,"Vigenere, best of %d keywords, both directions"%len(KW),""))
sc=bestcaesar(u0); nl=[bestcaesar(s) for s in shufs[:100]]; res.append(((sc-np.mean(nl))/np.std(nl),sc,"alphabet shifted, best of 25 shifts",""))
print("%-58s %7s %6s  %s"%("scheme","score","z","output starts"))
for z,sc,name,out in sorted(res,reverse=True): print("%-58s %7.2f %+6.1f  %s"%(name,sc,z,out))
print("\n%d schemes tried; by chance alone the best z among that many is about +2."%len(res))
# does 'aprejmez' work as numbers?
w="aprejmez"; print("\naprejmez as alphabet numbers:",[v(c) for c in w],"sum",sum(v(c) for c in w))
print("as line/position pairs:",[(v(a),v(b),grid.get((v(a),v(b)),'-'),grid.get((v(b),v(a)),'-')) for a,b in zip(w[::2],w[1::2])])

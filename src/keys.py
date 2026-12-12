"""Alternative keys: same pigpen shapes, but the grid rotated/flipped or filled in a different order."""
import csv, itertools, random, numpy as np, sys
import repair as R
from wordfreq import top_n_list, word_frequency
A=26
words=top_n_list('fr',30000); f=np.array([word_frequency(w,'fr') for w in words]); f/=f.sum()
g=np.random.default_rng(1); corpus=R.norm(''.join(words[i] for i in g.choice(len(words),size=600000,p=f)))
ix=(np.frombuffer(corpus.encode(),np.uint8)-97).astype(np.int64)
q=np.zeros(A**4); np.add.at(q,((ix[:-3]*A+ix[1:-2])*A+ix[2:-1])*A+ix[3:],1); Q=np.log((q+0.01)/q.sum())
def qs(s):
    p=(np.frombuffer(s.encode(),np.uint8)-97).astype(np.int64)
    return Q[((p[:-3]*A+p[1:-2])*A+p[2:-1])*A+p[3:]].mean() if len(p)>3 else -99
# glyph stream: (grid cell 0-8 | X cell 9-12, dotted?) per line
STD=["ab","cd","ef","gh","ij","kl","mn","op","qr","st","uv","xy","z"]   # cells: grid row-wise, then X: V, <, >, ^
cellof={}
for c,p in enumerate(STD):
    for d,ch in enumerate(p): cellof[ch]=(c,1-d)     # first letter of pair is the dotted one
rows=list(csv.reader(open('out/La Buse symbol transcription.csv', encoding='utf-8')))[1:]
lines=[[] for _ in range(17)]
for l,i,let,shape,dot,chk,note in rows:
    if len(let)==1 and let.isalpha():
        c,d=cellof[let]
        if let=='z': d=1 if dot=='yes' else 0
        lines[int(l)-1].append((c,d))
    else: lines[int(l)-1].append(None)
# symmetries of the 3x3 grid (as permutations of cells) and of the X (4 cells in cyclic order V,<,^,> = top,right,bottom,left)
def grid_syms():
    out=[]
    for rot in range(4):
        for fl in (0,1):
            perm=[]
            for c in range(9):
                r,k=divmod(c,3)
                if fl: k=2-k
                for _ in range(rot): r,k=k,2-r
                perm.append(r*3+k)
            out.append(("rot%d%s"%(rot*90,"+mirror" if fl else ""),perm))
    return out
XC=[9,10,12,11]   # top(V), right(<), bottom(^), left(>)
def x_syms():
    out=[]
    for rot in range(4):
        for fl in (0,1):
            perm={}
            for i,c in enumerate(XC):
                j=(-i)%4 if fl else i
                perm[c]=XC[(j+rot)%4]
            out.append(("Xrot%d%s"%(rot*90,"+mirror" if fl else ""),perm))
    return out
alpha="abcdefghijklmnopqrstuvwxyz"
def fills():
    F={}
    F["La Ronciere (pairs, by rows)"]=STD
    F["pairs, by columns"]=[STD[i] for i in (0,3,6,1,4,7,2,5,8)]+STD[9:]
    F["reversed alphabet in pairs"]=["zy","xw","vu","ts","rq","po","nm","lk","ji","hg","fe","dc","ba"]
    cl=[alpha[i+9]+alpha[i] for i in range(9)]+["ws","xt","yu","zv"]      # classic pigpen: A-I plain, J-R dotted; S-V plain, W-Z dotted
    F["classic pigpen (A-I plain, J-R dotted)"]=cl
    F["classic pigpen, by columns"]=[cl[i] for i in (0,3,6,1,4,7,2,5,8)]+cl[9:]
    F["pairs skipping J (I/J merged)"]=["ab","cd","ef","gh","ik","lm","no","pq","rs","tu","vx","yz","w"]
    return F
KEYS=[]
for fn,F in fills().items():
    for gn,gp in grid_syms():
        for xn,xp in x_syms():
            for sw in (0,1):
                def dec(c,d,F=F,gp=gp,xp=xp,sw=sw):
                    cc=gp[c] if c<9 else xp[c]; p=F[cc]
                    if len(p)==1: return p
                    return p[(1-d)^sw]
                KEYS.append(("%s | grid %s | %s | %s"%(fn,gn,xn,"dots swapped" if sw else "dots as is"),dec))
print(len(KEYS),"candidate keys")
def decode(seq,dec): return ''.join(dec(c,d) for c,d in seq)
def best(seq):
    sc=[(qs(decode(seq,dec)),name) for name,dec in KEYS]; sc.sort(reverse=True); return sc
allseq=[x for l in lines for x in l if x]
sc=best(allseq); ident=qs(decode(allseq,KEYS[0][1]))
print("WHOLE TEXT: standard key %.2f | best 3:"%ident); [print("   %.2f  %s"%s) for s in sc[:3]]
_std=decode(allseq,KEYS[0][1]); _alt=[x for x in sc if decode(allseq,dict(KEYS)[x[1]])!=_std][0]   # skip keys that are the standard key under another name
print("   best key that reads differently from the standard one: %.2f; median over all keys %.2f"%(_alt[0],np.median([s[0] for s in sc])))
rng=random.Random(2)
def null(seq,n=20):
    m=[]
    for _ in range(n):
        s=seq[:]; rng.shuffle(s); m.append(max(qs(decode(s,dec)) for _,dec in KEYS))
    return np.mean(m),np.std(m)
print("\nPER LINE: standard-key score, best alternative key, and what best-of-%d gives on the same glyphs shuffled"%len(KEYS))
for k,l in enumerate(lines):
    seq=[x for x in l if x]; sc=best(seq); std=qs(decode(seq,KEYS[0][1])); _sd=decode(seq,KEYS[0][1]); alt=[s for s in sc if decode(seq,dict(KEYS)[s[1]])!=_sd][0]
    nm,ns=null(seq,12)
    print("%2d std %.2f | best alt %.2f (z=%+.1f vs shuffled best) %s -> %s"%(k+1,std,alt[0],(alt[0]-nm)/ns,alt[1][:70],decode(seq,dict(KEYS)[alt[1]])[:34]))
# the unread stretches
txt=[''.join(STD[c][1-d] if c<12 else 'z' for c,d in [x for x in l if x]) for l in lines]; T=''.join(txt)
UN=["sqeseaj","funekort","filttins","pertotitousn","dhrengt","ngraaietpor","jnourlairepiter","lenen","etsurrunvovlen","quilniseiudfk","hmetsedete","resscfvmm","plfautnrendreudlquundiffurqecieefurtetlesl"]
flat=[x for l in lines for x in l if x]; useq=[]
for u in UN:
    i=T.find(u); assert i>=0,u; useq+=flat[i:i+len(u)]
sc=best(useq); nm,ns=null(useq,25)
print("\nUNREAD STRETCHES together (%d glyphs): standard %.2f | best alternative %.2f | shuffled best-of-all-keys %.2f +- %.2f"%(len(useq),qs(decode(useq,KEYS[0][1])),[x for x in sc if decode(useq,dict(KEYS)[x[1]])!=decode(useq,KEYS[0][1])][0][0],nm,ns))
for s in sc[:4]: print("   %.2f %s -> %s"%(s[0],s[1],decode(useq,dict(KEYS)[s[1]])[:60]))

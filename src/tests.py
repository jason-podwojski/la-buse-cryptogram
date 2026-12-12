import random, numpy as np, repair as R
from wordfreq import top_n_list, word_frequency
A=26
np.random.seed(0)
words = top_n_list('fr', 30000); f = np.array([word_frequency(w,'fr') for w in words]); f/=f.sum()
g = np.random.default_rng(1); corpus = R.norm(''.join(words[i] for i in g.choice(len(words), size=600000, p=f)))
ix = (np.frombuffer(corpus.encode(), np.uint8)-97).astype(np.int64)
q = np.zeros(A**4); np.add.at(q, ((ix[:-3]*A+ix[1:-2])*A+ix[2:-1])*A+ix[3:], 1); Q = np.log((q+0.01)/q.sum())
def arr(s): return (np.frombuffer(s.encode(), np.uint8)-97).astype(np.int64)
def qs(p): return Q[((p[:-3]*A+p[1:-2])*A+p[2:-1])*A+p[3:]].mean()
rng = random.Random(11)
def order_z(s, n=300):
    a = arr(s); base = qs(a); sh=[]
    for _ in range(n):
        l = list(s); rng.shuffle(l); sh.append(qs(arr(''.join(l))))
    return base, (base-np.mean(sh))/np.std(sh)
def climb(s, restarts=8):
    C = arr(s); best=-1e9
    for r in range(restarts):
        key = np.random.permutation(A); sc = qs(key[C]); stale=0
        while stale<3000:
            i,j = rng.sample(range(A),2); key[i],key[j]=key[j],key[i]; ns=qs(key[C])
            if ns>sc: sc,stale=ns,0
            else: key[i],key[j]=key[j],key[i]; stale+=1
        best=max(best,sc)
    return best
real = R.norm(R.REAL, keep="2/"); st,toks,Rd = R.stats(real); res = st['res']
readable = ''.join(real[a:b] for (a,b,w,e),r in zip(toks,Rd) if r)
print("REAL residue n=%d IoC=%.4f | readable n=%d IoC=%.4f"%(len(res),R.ioc(res),len(readable),R.ioc(readable)))
print("order test (quadgram mean, z vs shuffles): residue %.2f z=%.1f | readable %.2f z=%.1f"%(*order_z(res),*order_z(readable)))
print("residue: identity-key score %.3f | best key found by blind hill-climb %.3f"%(qs(arr(res)), climb(res)))
sh=[]
for _ in range(4):
    l=list(res); rng.shuffle(l); sh.append(climb(''.join(l),4))
print("  same hill-climb on shuffled residue (overfit baseline): %.3f +- %.3f"%(np.mean(sh),np.std(sh)))
# simple transforms of the residue
def cover(s): 
    return 1-R.stats(s)[0]['res_frac']
tr = {"as-is":res,"reversed":res[::-1],"all dots flipped":''.join(R.DOT.get(c,c) for c in res),"atbash":''.join(chr(219-ord(c)) for c in res),
      "every 2nd":res[::2],"every 3rd":res[::3]}
for k in range(1,26): tr["caesar+%d"%k]=''.join(chr((ord(c)-97+k)%26+97) for c in res)
cv = sorted(((cover(v),k) for k,v in tr.items()), reverse=True)
print("transform -> share re-readable as French:", [(k,round(c,2)) for c,k in cv[:6]])
# letter counts: K and digit set
whole = R.norm(R.REAL)
print("K count whole text:", whole.count('k'), "| W,X,Y:", [whole.count(c) for c in "wxy"])
# per-line readable share
lines=[R.norm(l,keep="2/") for l in R.REAL.split("\n")]; b=np.cumsum([len(l) for l in lines]); cov=np.zeros(len(real))
for (a,bb,w,e),r in zip(toks,Rd):
    if r: cov[a:bb]=1
s0=0
print("readable share by line:", [round(float(cov[s0:(s0:=e)].mean()),2) for e in b])
# control residues at matched corruption
crng = random.Random(21); rows=[]
for name,txt in R.CONTROLS.items():
    t=R.norm(txt)
    for _ in range(15):
        c = R.corrupt(t,.12,.05,crng); s2,_,_ = R.stats(c); r2=s2['res']
        if len(r2)>40: rows.append((s2['res_frac'],R.ioc(r2),order_z(r2,100)[1],s2['res_dig']))
rows=np.array(rows)
print("CONTROL (true French + 12%% dot flips + 5%% random), %d runs: residue %.0f%%+-%.0f | resIoC %.3f+-%.3f | order z %.1f+-%.1f | digit share %.2f+-%.2f"%(len(rows),100*rows[:,0].mean(),100*rows[:,0].std(),rows[:,1].mean(),rows[:,1].std(),rows[:,2].mean(),rows[:,2].std(),rows[:,3].mean(),rows[:,3].std()))
print("REAL digit share of residue %.2f vs whole %.2f"%(st['res_dig'], sum(c in R.DIG for c in whole)/len(whole)))

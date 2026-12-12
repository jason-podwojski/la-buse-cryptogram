"""Selection tests: does picking letters out of the text by a rule (acrostic, column, every nth) spell anything?"""
import random, numpy as np, sys
import repair as R
from wordfreq import top_n_list, word_frequency
src=open('grid.py').read(); exec(src[:src.index("TENT=[")].split("RUNS=[")[0])
A=26
words=top_n_list('fr',30000); f=np.array([word_frequency(w,'fr') for w in words]); f/=f.sum()
g=np.random.default_rng(1); corpus=R.norm(''.join(words[i] for i in g.choice(len(words),size=600000,p=f)))
ix=(np.frombuffer(corpus.encode(),np.uint8)-97).astype(np.int64)
q=np.zeros(A**4); np.add.at(q,((ix[:-3]*A+ix[1:-2])*A+ix[2:-1])*A+ix[3:],1); Q=np.log((q+0.01)/q.sum())
def qs(p):
    return float(Q[((p[:-3]*A+p[1:-2])*A+p[2:-1])*A+p[3:]].mean())
line=[s['line'] for s in sym]; pos=[s['idx'] for s in sym]
L=[i for i in range(len(S)) if S[i].isalpha()]            # indices of letters in the full stream
N=len(L); li={i:k for k,i in enumerate(L)}                # stream index -> letter number
rows=[[li[i] for i in range(len(S)) if line[i]==l and i in li] for l in range(1,18)]
FAM={}
def add(fam,name,idx):
    if len(idx)>=8: FAM.setdefault(fam,[]).append((name,np.array(idx)))
# acrostics and line-based picks
for k in range(0,6):
    add("line picks","letter %d of each line"%(k+1),[r[k] for r in rows if len(r)>k])
    add("line picks","letter %d from the end of each line"%(k+1),[r[-1-k] for r in rows if len(r)>k])
add("line picks","diagonal down-right",[r[j] for j,r in enumerate(rows) if len(r)>j])
add("line picks","diagonal down-left",[r[-1-j] for j,r in enumerate(rows) if len(r)>j])
add("line picks","diagonal, 2 across per line",[r[2*j] for j,r in enumerate(rows) if len(r)>2*j])
add("line picks","first and last of each line",[x for r in rows for x in (r[0],r[-1])])
add("line picks","middle letter of each line",[r[len(r)//2] for r in rows])
# columns by drawn position
grid={(line[i],pos[i]):li[i] for i in range(len(S)) if i in li}
for c in range(1,36):
    col=[grid[(l,c)] for l in range(1,18) if (l,c) in grid]; add("columns","column %d"%c,col)
    add("columns","columns %d-%d read down"%(c,c+1),[grid[(l,cc)] for l in range(1,18) for cc in (c,c+1) if (l,cc) in grid])
# every nth letter
for n in range(2,41):
    for off in range(n): add("every nth letter","every %dth from letter %d"%(n,off+1),list(range(off,N,n)))
# number sequences
def primes(m):
    return [k for k in range(2,m) if all(k%d for d in range(2,int(k**.5)+1))]
fib=[1,2]; 
while fib[-1]<N: fib.append(fib[-1]+fib[-2])
add("number sequences","prime positions",[k-1 for k in primes(N+1)])
add("number sequences","triangular positions",[k*(k+1)//2-1 for k in range(1,40) if k*(k+1)//2<=N])
add("number sequences","square positions",[k*k-1 for k in range(1,23) if k*k<=N])
add("number sequences","Fibonacci positions",[k-1 for k in fib if k<=N])
# neighbours of the non-letter marks and of the odd-dot glyphs
marks=[i for i in range(len(S)) if not S[i].isalpha()]
add("around the marks","letters just before and after each non-letter mark",[li[j] for i in marks for j in (i-1,i+1) if j in li])
add("around the marks","two letters after each mark",[li[j] for i in marks for j in (i+1,i+2) if j in li])
odd=[(1,21),(3,1),(5,12),(5,33),(9,26),(13,25),(15,15),(1,5)]
add("around the marks","the glyphs with a dot outside the shape, plus the D",[li[i] for i in range(len(S)) if (line[i],pos[i]) in odd and i in li])
# slips: the letters that had to be corrected in the readings, as drawn and as corrected
T0=np.array([ord(S[i])-97 for i in L])
rng=random.Random(5)
print("%d letters; %d selections in %d families\n"%(N,sum(len(v) for v in FAM.values()),len(FAM)))
def famstats(T):
    out={}
    for fam,sel in FAM.items():
        sc=[]
        for name,idx in sel:
            p=T[idx]; sc.append(max(qs(p),qs(p[::-1])))
        out[fam]=sc
    return out
real=famstats(T0); NS=200; nulls={fam:[] for fam in FAM}
for _ in range(NS):
    T=T0.copy(); np.random.default_rng(rng.randrange(10**9)).shuffle(T); st=famstats(T)
    for fam in FAM: nulls[fam].append(st[fam])
for fam,sel in FAM.items():
    nl=np.array(nulls[fam]); mu,sd=nl.mean(0),nl.std(0)+1e-9; z=(np.array(real[fam])-mu)/sd
    nmax=((nl-mu)/sd).max(1); k=int(np.argmax(z)); pval=float((nmax>=z[k]).mean())
    name,idx=sel[k]; txt=''.join(chr(97+c) for c in T0[idx])
    print("%-18s %4d selections | most French-like: %-42s z=%+.1f | best z expected by chance %.1f +- %.1f | p=%.2f"%(fam,len(sel),name,z[k],nmax.mean(),nmax.std(),pval))
    print("%-18s      reads: %s"%("",txt[:70]))
print()
for name,idx in FAM["line picks"][:2]+FAM["line picks"][1:2]: pass
show=[("line picks",0),("line picks",1),("line picks",12),("line picks",13),("around the marks",0),("around the marks",2)]
for fam,k in show:
    name,idx=FAM[fam][k]; print("%-52s %s"%(name,''.join(chr(97+c) for c in T0[idx])))

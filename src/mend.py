"""For an unread stretch: which French words could it be, if written with the key but written wrong?
Allowed slips, cheapest first: dot added/dropped; by-ear spelling (dropped double or silent letter, g/j, c/k/q, s/c/z);
a missing or extra stroke; a plaintext handwriting look-alike; a botched glyph to ignore; anything else."""
import math, random, sys, heapq, numpy as np
import repair as R
from wordfreq import top_n_list, word_frequency
DOT=R.DOT
SIDES={'ab':'RB','cd':'LBR','ef':'LB','gh':'TRB','ij':'LTRB','kl':'LTB','mn':'TR','op':'LTR','qr':'TL'}
cell={}
for p,s in SIDES.items(): cell[p[0]]=(set(s),1); cell[p[1]]=(set(s),0)
EAR=[set("jg"),set("kcq"),set("scz"),set("iy"),set("fv"),set("ae"),set("ou")]
HAND=[set("il"),set("nu"),set("ce"),set("rv"),set("ao"),set("fs"),set("rt"),set("nm")]
def sub(o,t):
    if o==t: return 0,''
    if DOT.get(o)==t: return 2.5,'dot'
    if any(o in g and t in g for g in EAR): return 3.0,'ear'
    if o in cell and t in cell and len(cell[o][0]^cell[t][0])==1: return (4.5,'stroke') if cell[o][1]==cell[t][1] else (6.5,'stroke+dot')
    if any(o in g and t in g for g in HAND): return 5.5,'hand'
    return 10.0,'other'
SUB={o:{t:sub(o,t) for t in "abcdefghijklmnopqrstuvwxyz"} for o in "abcdefghijklmnopqrstuvwxyz"}
LEX={}
for w in top_n_list('fr',40000):
    n=R.norm(w)
    if len(n)>=2 or n in 'ay': LEX[n]=LEX.get(n,0)+word_frequency(w,'fr')
for w,f in dict(prenez=3e-5,mettez=2e-5,tirez=1e-5,pesez=2e-6,pilez=1e-6,faites=1e-4,onguent=2e-6,pigeons=5e-6,soufre=3e-6,paillarder=3e-7,engrosser=3e-7,enfanter=1e-6,engendrer=2e-6,aiguillette=3e-7,fiente=5e-7,crotte=2e-6,secher=2e-6,sechez=5e-7,broyez=5e-7,melez=1e-6,ajoutez=2e-6,coupez=2e-6,otez=5e-7,arrachez=5e-7,apprenez=2e-6,jument=2e-6,chienne=2e-6,ficelle=2e-6,corde=1e-5,dormir=3e-5,endormir=3e-6,tranquille=1e-5,debauchee=3e-7,grosse=2e-5,enceinte=1e-5,quelqu=1e-4).items(): LEX[w]=max(LEX.get(w,0),f)
TRIE={}
for w,f in LEX.items():
    nd=TRIE
    for ch in w: nd=nd.setdefault(ch,{})
    nd['$']=(-math.log(f)+2,w)
MAXC=13.5
def matches(S,i0,botched=()):
    out={}
    def rec(nd,i,c,prev,ops,ncons):
        if c>MAXC: return
        if '$' in nd and i>i0:
            wc,w=nd['$']; edits=c
            if len(w)>=3 or edits==0:
                k=(i,w)
                if k not in out or wc+c<out[k][0]: out[k]=(wc+c,ops)
        if i<len(S):
            o=S[i]
            for t,(sc,kind) in SUB[o].items():
                if t in nd and sc<10: rec(nd[t],i+1,c+sc,t,ops+((o+'>'+t+' '+kind,) if sc else ()),ncons+1)
            if ncons>0: rec(nd,i+1,c+(1.5 if i in botched else 8.0),prev,ops+(('drop '+o+(' (odd glyph)' if i in botched else ''),)),ncons)   # ignore a glyph
        for t in nd:                                                  # letter the writer left out
            if t=='$': continue
            ic=1.0 if t==prev else 6.0
            if ncons>0: rec(nd[t],i,c+ic,t,ops+(('add '+t+(' (double)' if t==prev else ''),)),ncons)
    rec(TRIE,i0,0.0,'',(),0)
    # silent endings: allow word+missing final e/s/t/z
    return [(i,w,c,ops) for (i,w),(c,ops) in out.items()]
def readings(S,k=8,botched=()):
    n=len(S); M=[matches(S,i,botched) for i in range(n)]
    best=[[] for _ in range(n+1)]; best[0]=[(0.0,())]
    for i in range(n):
        if not best[i]: continue
        cand=[(i+1,'['+S[i]+']',9.0,())]+M[i]
        for j,w,c,ops in cand:
            for bc,bp in best[i]:
                best[j].append((bc+c,bp+((w,ops),)))
        for j in set(x[0] for x in cand):
            seen={}; 
            for c,p in sorted(best[j],key=lambda x:x[0]):
                key=tuple(w for w,_ in p)
                if key not in seen: seen[key]=(c,p)
                if len(seen)>=k*3: break
            best[j]=sorted(seen.values(),key=lambda x:x[0])[:k*3]
    return best[n][:k]
if __name__=="__main__":
    rng=random.Random(6)
    JOBS=[("aprejmez","… une paire de pigeons",(4,)),("qeseaj","2 coeurs … tête cheval",()),("efovtre","cuillère de miel … vous en faites un onguent",()),
          ("pertotitousn","sur le passage de la … voulez",()),("dhrengt","pour empêcher une femme … vous n'avez qu'à",()),("hmetsedete","se faire d'un … [?] dre dans du vin",()),
          ("funekort","tête cheval …",()),("vengraaietpor","et pour … épingle ou aiguille",()),("jnourlairepiter","sur l'oreille … un chien turc",())]
    for s,ctx,bot in JOBS:
        rd=readings(s,6,bot); null=[]
        for _ in range(12):
            l=list(s); rng.shuffle(l); r=readings(''.join(l),1); null.append(r[0][0]/len(s))
        print("\n%s   (context: %s)   chance level for these letters: %.2f +- %.2f per letter"%(s.upper(),ctx,np.mean(null),np.std(null)))
        for c,p in rd:
            ops=[o for w,os in p for o in os]
            print("   %5.2f  %-28s %s"%(c/len(s),' '.join(w for w,_ in p),'; '.join(ops) if ops else 'as drawn'))

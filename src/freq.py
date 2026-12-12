import re, random, numpy as np, collections
src=open('grid.py').read(); exec(src[:src.index("CW,GH,LH,BH")])
runof=[r if (r is not None and r<NSOLID) else None for r in runof]   # "unread" = outside the solid readings only
read=''.join(S[i] for i in range(len(S)) if runof[i] is not None and S[i].isalpha())
unread=''.join(S[i] for i in range(len(S)) if runof[i] is None and S[i].isalpha())
print("read",len(read),"unread",len(unread))
al="abcdefghijklmnopqrstuvwxyz"
def fv(t): return np.array([t.count(c) for c in al])/len(t)
FR=dict(e=14.7,a=7.6,s=7.9,i=7.5,t=7.2,n=7.1,r=6.6,u=6.3,l=5.5,o=5.8,d=3.7,c=3.3,m=3.0,p=2.5,v=1.8,q=1.4,f=1.1,b=0.9,g=0.9,h=0.7,j=0.6,x=0.4,y=0.1,z=0.3,k=0.05,w=0.02)
fr=np.array([FR[c] for c in al])/100
fa,fb=fv(read),fv(unread)
print("\nrank  read part      unread part    ordinary French")
ra=sorted(al,key=lambda c:-fa[al.index(c)]); rb=sorted(al,key=lambda c:-fb[al.index(c)]); rf=sorted(al,key=lambda c:-FR[c])
for i in range(10): print("%2d    %s %4.1f%%        %s %4.1f%%        %s %4.1f%%"%(i+1,ra[i],100*fa[al.index(ra[i])],rb[i],100*fb[al.index(rb[i])],rf[i],FR[rf[i]]))
cor=lambda x,y: float(np.corrcoef(x,y)[0,1])
print("\ncorrelation of symbol frequencies: unread vs read %.2f | unread vs French %.2f | read vs French %.2f"%(cor(fa,fb),cor(fb,fr),cor(fa,fr)))
rng=random.Random(1); same=[]; other=[]
allr=list(read)
for _ in range(2000):
    rng.shuffle(allr); a=''.join(allr[:len(unread)]); b=''.join(allr[len(unread):]); same.append(cor(fv(a),fv(b)))
    p=list(al); rng.shuffle(p); m=dict(zip(al,p)); other.append(cor(fa,fv(''.join(m[c] for c in unread))))
print("expected if same key (two samples of the read part, same sizes): %.2f +- %.2f"%(np.mean(same),np.std(same)))
print("expected if unread used a different letter-to-symbol key:        %.2f +- %.2f  (max of 2000: %.2f)"%(np.mean(other),np.std(other),max(other)))
for n in (3,4):
    c=collections.Counter(unread[i:i+n] for i in range(len(unread)-n+1)); print("repeated %d-symbol groups in unread:"%n,[(k,v) for k,v in c.most_common(12) if v>1])

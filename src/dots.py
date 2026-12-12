import cv2, numpy as np, json
src=open('read.py').read(); exec(src[:src.index("assert [len(r)")])
flat=[(k,i) for k in range(17) for i in range(len(B[k]))]
rows=json.load(open('out/rows.json'))
def fvec(g,N=28):
    m=bw[g['y0']:g['y1'],g['x0']:g['x1']]; h,w=m.shape; s=max(h,w); sq=np.zeros((s,s),np.uint8); sq[(s-h)//2:(s-h)//2+h,(s-w)//2:(s-w)//2+w]=m
    v=cv2.GaussianBlur(cv2.resize(sq,(N,N),interpolation=cv2.INTER_AREA),(3,3),0).astype(np.float32).ravel(); return v/(np.linalg.norm(v)+1e-6)
F=np.array([fvec(B[k][i]) for k,i in flat]); ref=[REF[k][i] for k,i in flat]
flag=[]
for n,(k,i) in enumerate(flat):
    r=ref[n]
    if r in "#*?2/z": rows[n]['loo']=r; continue
    same=[j for j in range(len(flat)) if j!=n and ref[j] in PAIR[r]]
    d=((F[same]-F[n])**2).sum(1); o=np.argsort(d)[:7]; sc={}
    for j in o: sc[ref[same[j]]]=sc.get(ref[same[j]],0)+1/(d[j]+.03)
    p=max(sc,key=sc.get); rows[n]['loo']=p; rows[n]['looconf']=round(float(sc[p]/sum(sc.values())),2)
    if p!=r or rows[n]['looconf']<0.7 or rows[n]['ndots']>=2: flag.append(n)
json.dump(rows,open('out/rows.json','w'))
print(len(flag),"flagged;", sum(rows[n]['loo']!=ref[n] for n in flag),"LOO disagreements")
# contact sheet
S=4; cells=[]
for n in flag:
    r=rows[n]; pad=8
    c=img[max(0,r['y0']-pad-6):r['y1']+pad+6, max(0,r['x0']-pad):r['x1']+pad]; c=cv2.resize(c,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    cell=np.full((230,190,3),255,np.uint8); h=min(c.shape[0],190); w=min(c.shape[1],190); cell[:h,:w]=c[:h,:w]
    cv2.putText(cell,"L%d#%d %s>%s"%(r['line'],r['idx'],r['ref'],r['loo']),(2,212),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,0,200),2)
    cells.append(cell)
per=8
for s in range(0,len(cells),per*4):
    chunk=cells[s:s+per*4]
    while len(chunk)%per: chunk.append(np.full((230,190,3),255,np.uint8))
    cv2.imwrite('out/flag%d.png'%(s//(per*4)), np.vstack([np.hstack(chunk[a:a+per]) for a in range(0,len(chunk),per)]))
print([(rows[n]['line'],rows[n]['idx'],ref[n],rows[n]['loo'],rows[n].get('looconf'),rows[n]['ndots']) for n in flag])

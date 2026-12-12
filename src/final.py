import json, numpy as np, csv, cv2, sys
import repair as R
rows=json.load(open('out/rows.json')); G2=json.load(open('out/glyphs2.json'))
OV={(9,1):'q',(9,21):'g'}
NOTE={(1,5):"rounded D-like form; read as undotted square (j)",(1,8):"dotted chevron",(3,22):"dotted chevron",(6,16):"dotted chevron",
(5,6):"undotted chevron",(6,6):"undotted chevron",(2,1):"plain numeral 2; cluster of 4 loose dots beneath",(6,17):"plain numeral 2",
(14,26):"composite: chevron with two dots, not a key shape (published as s/u)",(15,9):"round stippled blot, not a pen stroke",
(16,9):"plain slash, not a key shape",(16,10):"heavily over-inked",(1,21):"square with dot above, outside the shape (i or j)",
(3,1):"two loose dots above, none inside (f, or e)",(5,12):"dot above, outside the shape (p or o)",(5,33):"dot above, outside the shape (n or m)",
(9,26):"dot low and partly outside (p or o)",(13,25):"mark at top right (f or e)",(15,15):"dot above right, outside (d or c)",
(9,1):"clearly Gamma with dot = q; several published versions give e",(9,21):"clearly dotted = g; published f; h (undotted) would give debauchee",
(5,17):"present in image; missing from the published version used earlier",(13,23):"present in image; missing from published version",
(15,13):"Gamma with dot = q; missing from published version",(2,27):"extra blob on stem and loose dot below"}
DOTTED=set("acegikmoqsux"); 
out=[]; lines=[[] for _ in range(17)]
for r in rows:
    k=(r['line'],r['idx']); let=OV.get(k,r['ref'])
    if let=='#': let,shape,dot='[composite]','?',''
    elif let=='*': let,shape,dot='[blot]','-',''
    elif let=='?': let,shape,dot='q','qr','yes'
    elif let in '2/': shape,dot=let,''
    elif let=='z': shape='z'; dot='yes' if k in [(1,8),(3,22),(6,16)] else 'no'
    else: shape=R.DOT[let]+let if let in DOTTED else let+R.DOT[let]; shape=''.join(sorted(shape)); dot='yes' if let in DOTTED else 'no'
    chk='eye' if (k in NOTE or r.get('looconf',1)<0.7 or r.get('loo')!=r['ref'] or r['ndots']>=2) else 'auto'
    out.append([r['line'],r['idx'],let,shape,dot,chk,NOTE.get(k,'')]); lines[r['line']-1].append(let if len(let)==1 else ('#' if 'comp' in let else '*'))
with open('out/La Buse symbol transcription.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['line','position','reading','key cell','dotted','checked','note']); w.writerows(out)
print(sum(o[5]=='eye' for o in out),"checked by eye of",len(out))
IMG=[''.join(l) for l in lines]
for l in IMG: print(l)
json.dump(IMG,open('out/imgtext.json','w'))
# gaps
gaps=[]
for k in range(17):
    rs=[r for r in rows if r['line']==k+1]
    for a,b in zip(rs,rs[1:]): gaps.append((b['x0']-a['x1'],k+1,a['idx'],b['idx']))
g=np.array([x[0] for x in gaps]); med=np.median(g); mad=np.median(abs(g-med))*1.48
print("gap median %.1f px, robust sd %.1f"%(med,mad))
print("wide gaps (>4 sd):",[(x[1],x[2],x[3],int(x[0])) for x in gaps if x[0]>med+4*mad])
print("left margins:",[min(r['x0'] for r in rows if r['line']==k+1) for k in range(17)])
print("right ends:",[max(r['x1'] for r in rows if r['line']==k+1) for k in range(17)])
# rerun letter-level stats on image-faithful text
S=''.join(c for c in ''.join(IMG) if c.isalpha() or c in '2/')
st,toks,Rd=R.stats(S); print({k:(round(v,3) if isinstance(v,float) else v) for k,v in st.items() if k!='res'})
print("K count",S.count('k'),"total letters",sum(c.isalpha() for c in S))
# annotated image
img=cv2.imread('../data/la_ronciere_1934_plate_scan.png'); big=cv2.resize(img,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
for r,o in zip(rows,out):
    col=(0,0,220) if o[6] else (0,120,0); cx=(r['x0']+r['x1'])
    lab=o[2] if len(o[2])==1 else '?'
    cv2.putText(big,lab,(cx-8,2*r['y1']+26),cv2.FONT_HERSHEY_SIMPLEX,0.7,col,2,cv2.LINE_AA)
    if o[6]: cv2.rectangle(big,(2*r['x0']-4,2*r['y0']-4),(2*r['x1']+4,2*r['y1']+4),(0,0,220),2)
cv2.imwrite('out/La Buse annotated.png',big)

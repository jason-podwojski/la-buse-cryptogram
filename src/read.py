import cv2, numpy as np, json, sys
exec(open('sym.py').read().split("flat=[(k,i)")[0].replace('print("split failed"','pass #'))
REF = """aprejmezunepairedepijontiresket
2doeursqeseajtetecheralfunekort
filttinshientecuprenezuneculliere
demielleefovtrefousenfaitesuneongat
mettezsurkepataiedelapertotitousn
vpulezolvsprenez2letcassesurlech
eminilfautqoeuttoitanoitiecouue
povrenpecgerunefemmedhrengtvousnave
euavoussererladobaucfeaetpourve
ngraaietporepingleoueiuileturlor
eiljnourlairepiterunchientupqun
lenendelamerdebientecjeetsurru
nvovlenquilniseiudfkuunefemmrq
iveutsefairedunhmetsedete#dre
dansduui*oou?ndormirunhommr
esscfvmm/plfautnrendreudlq
uundiffurqecieefurtetlesl""".split("\n")
assert [len(r) for r in REF]==[len(b) for b in B], ([len(r) for r in REF],[len(b) for b in B])
flat=[(k,i) for k in range(17) for i in range(len(B[k]))]
X=np.array([vec(B[k][i]) for k,i in flat]); Y=[PAIR.get(REF[k][i],REF[k][i]) for k,i in flat]
rows=[]
for n,(k,i) in enumerate(flat):
    d=((X-X[n])**2).sum(1); d[n]=9; o=np.argsort(d)[:5]; sc={}
    for j in o:
        if Y[j] in "#*?": continue
        sc[Y[j]]=sc.get(Y[j],0)+1/(d[j]+.05)
    shp=max(sc,key=sc.get); conf=sc[shp]/sum(sc.values())
    body,dots=parts(B[k][i]); nd=len(dots)
    by0=min(m['y'] for m in body); by1=max(m['y']+m['h'] for m in body); bx0=min(m['x'] for m in body); bx1=max(m['x']+m['w'] for m in body)
    outside=[m for m in dots if m['cy']<by0-1 or m['cy']>by1+1 or m['cx']<bx0-1 or m['cx']>bx1+1]
    ref=REF[k][i]
    if len(shp)==2: let = shp[0] if nd else shp[1]
    else: let = shp
    rows.append(dict(line=k+1,idx=i+1,ref=ref,shape=shp,conf=round(float(conf),2),ndots=nd,outside=len(outside),img=let,nn=round(float(d[o[0]]),3),
                     x0=B[k][i]['x0'],x1=B[k][i]['x1'],y0=B[k][i]['y0'],y1=B[k][i]['y1']))
json.dump(rows,open('out/rows.json','w'))
for k in range(17):
    print("%2d img %s"%(k+1,''.join(r['img'] if r['ref'] not in '#*?' else r['ref'] for r in rows if r['line']==k+1)))
    print("   ref %s"%REF[k])
sd=[r for r in rows if r['ref'] not in '#*?2/' and PAIR[r['ref']]!=r['shape']]
print("shape disagreements:",[(r['line'],r['idx'],r['ref'],r['shape'],r['conf']) for r in sd])
dd=[r for r in rows if r['ref'] not in '#*?2/' and PAIR[r['ref']]==r['shape'] and r['img']!=r['ref']]
print("dot disagreements:",len(dd),[(r['line'],r['idx'],r['ref'],r['img']) for r in dd])
print("multi-dot:",[(r['line'],r['idx'],r['ref'],r['ndots'],r['outside']) for r in rows if r['ndots']>=2])
print("outlier shapes:",[(r['line'],r['idx'],r['ref'],r['nn']) for r in sorted(rows,key=lambda r:-r['nn'])[:14]])

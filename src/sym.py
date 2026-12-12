import cv2, numpy as np, json, sys
import repair as R
bw = cv2.imread('out/bw.png',0); img=cv2.imread('../data/la_ronciere_1934_plate_scan.png')
G = json.load(open('out/glyphs.json'))
B = [[g for g in gs if not g.get('speck')] for gs in G]
SPECK = [[g for g in gs if g.get('speck')] for gs in G]
def split(k,i):   # split merged glyph at the column of least ink near the middle
    g=B[k][i]; cols=(bw[g['y0']:g['y1'],g['x0']:g['x1']]>0).sum(0); w=len(cols); lo,hi=int(w*.3),int(w*.7)
    c=lo+int(np.argmin(cols[lo:hi])); ms=g['m']
    a=[m for m in ms if m['cx']<g['x0']+c]; b=[m for m in ms if m['cx']>=g['x0']+c]
    def mk(ms): return dict(x0=min(m['x'] for m in ms),x1=max(m['x']+m['w'] for m in ms),y0=min(m['y'] for m in ms),y1=max(m['y']+m['h'] for m in ms),m=ms,a=sum(m['a'] for m in ms))
    if a and b: B[k][i:i+1]=[mk(a),mk(b)]
    else: print("split failed",k+1,i+1,len(ms))
split(3,32); split(9,2)
drop = B[8].pop(31); SPECK[8].append(drop)        # far-right speck on line 9
B[14][8]['special']='blot'
PAIR = {}
for a,b in ["ab","cd","ef","gh","ij","kl","mn","op","qr","st","uv","xy"]: PAIR[a]=PAIR[b]=a+b
PAIR['z']='z'; PAIR['2']='2'; PAIR['/']='/'
def parts(g):
    big=max(m['a'] for m in g['m'])
    body=[m for m in g['m'] if m['a']>=0.3*big or m['h']>=16 or m['w']>=16]
    dots=[m for m in g['m'] if m not in body and m['a']>=5]
    return body,dots
def vec(g,N=20):
    body,_=parts(g); x0=min(m['x'] for m in body);x1=max(m['x']+m['w'] for m in body);y0=min(m['y'] for m in body);y1=max(m['y']+m['h'] for m in body)
    m=bw[y0:y1,x0:x1]; h,w=m.shape; s=max(h,w); sq=np.zeros((s,s),np.uint8); sq[(s-h)//2:(s-h)//2+h,(s-w)//2:(s-w)//2+w]=m
    v=cv2.GaussianBlur(cv2.resize(sq,(N,N),interpolation=cv2.INTER_AREA),(3,3),0).astype(np.float32).ravel(); return v/(np.linalg.norm(v)+1e-6)
flat=[(k,i) for k in range(17) for i in range(len(B[k]))]
print("glyph count", len(flat), [len(b) for b in B])
json.dump(dict(B=B,SPECK=SPECK), open('out/glyphs2.json','w'))

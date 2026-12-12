import cv2, numpy as np, sys, json
img = cv2.imread(sys.argv[1]); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
bg = cv2.medianBlur(g, 51); d = cv2.subtract(bg, g)
_, bw = cv2.threshold(d, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
print("shape", g.shape, "otsu ok")
n, lab, st, cen = cv2.connectedComponentsWithStats(bw, 8)
comps = [dict(x=int(s[0]), y=int(s[1]), w=int(s[2]), h=int(s[3]), a=int(s[4]), cx=float(c[0]), cy=float(c[1]), id=i) for i,(s,c) in enumerate(zip(st,cen)) if i>0 and s[4]>=6]
big = [c for c in comps if c['h']>=18 or c['w']>=18]
# line bands from big comps' y-centres
prof = np.zeros(g.shape[0]); 
for c in big: prof[c['y']:c['y']+c['h']] += 1
rows = prof > 2; bands=[]; s=None
for y,v in enumerate(rows):
    if v and s is None: s=y
    if not v and s is not None:
        if y-s>15: bands.append((s,y))
        s=None
print(len(bands), bands)
json.dump(dict(bands=bands, comps=comps), open('out/comps.json','w'))
cv2.imwrite('out/bw.png', bw)

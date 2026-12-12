import cv2, numpy as np, json, sys
import repair as R
D = json.load(open('out/comps.json')); bands = D['bands']; comps = D['comps']
GAP = int(sys.argv[1]) if len(sys.argv)>1 else 1
lines = [[] for _ in bands]
for c in comps:
    k = min(range(len(bands)), key=lambda i: 0 if bands[i][0]-12<=c['cy']<=bands[i][1]+12 else min(abs(c['cy']-bands[i][0]),abs(c['cy']-bands[i][1]))+100)
    if bands[k][0]-14<=c['cy']<=bands[k][1]+14: lines[k].append(c)
G = []
for k, cs in enumerate(lines):
    cs.sort(key=lambda c: c['x']); groups=[]
    for c in cs:
        if groups and c['x'] <= groups[-1]['x1'] + GAP:
            groups[-1]['m'].append(c); groups[-1]['x1'] = max(groups[-1]['x1'], c['x']+c['w'])
        else: groups.append(dict(x0=c['x'], x1=c['x']+c['w'], m=[c]))
    # drop specks: groups with no big member and tiny area
    gs=[]
    for g_ in groups:
        a = sum(m['a'] for m in g_['m']); hh = max(m['h'] for m in g_['m']); ww=g_['x1']-g_['x0']
        g_['y0']=min(m['y'] for m in g_['m']); g_['y1']=max(m['y']+m['h'] for m in g_['m']); g_['a']=a
        if a < 40 and hh < 14: g_['speck']=True
        gs.append(g_)
    G.append(gs)
tl = [R.norm(l, keep="2/") for l in R.REAL.split("\n")]
for k,(gs,t) in enumerate(zip(G,tl)):
    body=[g for g in gs if not g.get('speck')]
    print(k+1, "glyphs", len(body), "specks", len(gs)-len(body), "transcr", len(t), "widths>45:", [g['x1']-g['x0'] for g in body if g['x1']-g['x0']>45])
json.dump(G, open('out/glyphs.json','w'))

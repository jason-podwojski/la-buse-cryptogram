import re, os, sys, collections, unicodedata, json
root=sys.argv[1] if len(sys.argv)>1 else 'freemmax_oa/0_source'   # path to a local clone of github.com/FreEM-corpora/FreEMmax_OA
cnt=collections.Counter(); nd=0; ntok=0; ndoc=collections.Counter()
tag=re.compile(r'<[^>]+>'); dt=re.compile(r'<date[^>]*when="(\d{4})'); wd=re.compile(r"[a-zàâäçéèêëîïôöùûüÿœæſ]+")
def norm(s):
    s=s.replace('ſ','s').replace('œ','oe').replace('æ','ae')
    s=unicodedata.normalize('NFD',s); return ''.join(c for c in s if 'a'<=c<='z')
for dp,dn,fn in os.walk(root):
    for f in fn:
        if not f.endswith('.xml'): continue
        p=os.path.join(dp,f)
        try: t=open(p,encoding='utf-8',errors='ignore').read()
        except Exception: continue
        m=dt.search(t[:20000]); 
        if not m: continue
        y=int(m.group(1))
        if not (1600<=y<=1790): continue
        i=t.find('<body'); body=tag.sub(' ',t[i:] if i>0 else t).lower()
        ws=[norm(w) for w in wd.findall(body)]; ws=[w for w in ws if w]
        seen=set(ws); 
        for w in seen: ndoc[w]+=1
        cnt.update(ws); nd+=1; ntok+=len(ws)
print("documents 1600-1790:",nd,"tokens:",ntok,"distinct:",len(cnt))
keep={w:c for w,c in cnt.items() if c>=3 and ndoc[w]>=2 and len(w)<=16}
print("kept (>=3 uses in >=2 documents):",len(keep))
json.dump(dict(total=ntok,words=keep),open('oldlex.json','w'))
for w in "pijon pigeon estain licol onguent paillarder engrosser fiente estron harenc icelle pertuis cuillere cueillere cueiller miel coeurs serrer debauchee aiguille esguille oreille".split(): print(w,cnt.get(w,0),end=' | ')

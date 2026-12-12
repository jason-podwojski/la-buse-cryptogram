import json, random, re, itertools, numpy as np, sys
import repair as R
IMG=json.load(open('out/imgtext.json')); S=''.join(IMG); L=''.join(c for c in S if c.isalpha())
DOT=R.DOT
# stroke neighbours: shapes that differ by one missing/extra side (same dot state)
SIDES={'ab':'RB','cd':'LBR','ef':'LB','gh':'TRB','ij':'LTRB','kl':'LTB','mn':'TR','op':'LTR','qr':'TL'}
cell={}
for p,s in SIDES.items(): cell[p[0]]=(set(s),1); cell[p[1]]=(set(s),0)
def kind(a,b):
    if a==b: return '='
    if DOT.get(a)==b: return 'dot'
    if a in cell and b in cell:
        d=len(cell[a][0]^cell[b][0])
        if d==1: return 'stroke' if cell[a][1]==cell[b][1] else 'stroke+dot'
    return 'OTHER'
print("== A. hand readings checked against the drawn symbols")
READ=[("tiresket","tiresles","tirez les"),("doeurs","coeurs","coeurs"),("kepataiedela","lepasajedela","le passage de la"),
("vpulezolvsprenez","voulezplusprenez","voulez. Plus, prenez"),("toitanoitiecouue","soitamoitiecouve","soit a moitie couve"),
("povrenpecgerunefemme","pourempecherunefemme","pour empecher une femme"),("quavoussererladobaucgea","quavoussererladobauchea","qu'a vous serrer la debauchee"),
("epingleoueiuileturloreil","epingleoueguilesurloreil","epingle ou aiguille sur l'oreille"),("delamerdebientecje","delamerdebiensecje","de la merde bien seche"),
("unchientupq","unchienturq","un chien turc"),("dansduui","dansduvi","dans du vi[n]"),("oouqndormirunhomm","pourndormirunhomm","pour endormir un homme"),
("unefemmrqiveutsefairedun","unefemmrqiveutsefairedun","une femme qui veut se faire d'un"),("fovtrefousenfaitesuneongat","fovtrefousenfaitesuneongat","[s]oufre, vous en faites un onguent")]
for o,t,fr in READ:
    assert o in S, o
    ks=[kind(a,b) for a,b in zip(o,t) if a!=b]
    print("  %-26s -> %-26s %-34s %s"%(o,t,fr,(', '.join("%s>%s %s"%(a,b,kind(a,b)) for a,b in zip(o,t) if a!=b) or 'as drawn')))
print("\n== B. treasure / navigation vocabulary, fuzzy (dot flips allowed), real text vs 300 shuffles")
V="tresor argent diamant pierre coffre caisse cache cacher enterre enfoui butin piastre lingot perle nord ouest levant couchant midi lieue lieues pied pieds toise brasse degre degres minute latitude longitude hauteur isle anse baie riviere ruisseau source roche rocher montagne morne caverne grotte trou arbre palmier plage sable recif passe pointe ancre mouillage navire vaisseau bateau canot boussole compas carte croix marque signe droite gauche cent mille vingt trente quarante cinquante soixante trois quatre cinq sept huit neuf onze douze deux mahe bourbon mascarin madagascar maurice".split()
def hits(T):
    out=[]
    for w in V:
        k=0 if len(w)<=4 else 1 if len(w)<=6 else 2; n=len(w)
        for i in range(len(T)-n+1):
            f=0
            for a,b in zip(T[i:i+n],w):
                if a!=b:
                    if DOT.get(a)==b: f+=1
                    else: f=99;break
                if f>k: break
            if f<=k: out.append((w,i,T[i:i+n]))
    return out
h=hits(L); rng=random.Random(9); cnt=[]
for _ in range(300):
    l=list(L); rng.shuffle(l); cnt.append(len(hits(''.join(l))))
print("  real hits: %d   shuffled: %.1f +- %.1f"%(len(h),np.mean(cnt),np.std(cnt)))
for w,i,o in h: print("   %-8s as '%s' in ...%s[%s]%s..."%(w,o,L[max(0,i-8):i],o,L[i+len(o):i+len(o)+8]))
print("\n== C. letter-coded digits (a e i o u = 1-5, l m n r = 6-9)")
D=dict(zip("aeioulmnr","123456789"))
runs=[(m.start(),m.group()) for m in re.finditer(r'[aeioulmnr]{5,}',L)]
sh=[]
for _ in range(300):
    l=list(L); rng.shuffle(l); sh.append(len(re.findall(r'[aeioulmnr]{5,}',''.join(l))))
print("  runs of 5+ digit-letters: real %d, shuffled %.1f +- %.1f; longest real %d"%(len(runs),np.mean(sh),np.std(sh),max(len(r) for _,r in runs)))
for i,r in sorted(runs,key=lambda x:-len(x[1]))[:8]: print("   %-12s = %s   (context ...%s[%s]%s...)"%(r,''.join(D[c] for c in r),L[max(0,i-6):i],r,L[i+len(r):i+len(r)+6]))

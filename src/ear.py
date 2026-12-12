"""Sounds-like + period-word mending. Extends mend.py: every dictionary word is also entered under the
spellings a by-ear writer might use (shien for chien, serer for serrer, pijon for pigeon), and old words are added."""
import re, math, random, sys, numpy as np
import mend as M
OLD="""personne icelle iceluy pertuis huis seuil porte licol licou longe queue crin poil sabot estain etain plomb cuivre ecu teston liard denier fil filet noeud
aiguillette engrosser engrossee grosse enceinte concevoir paillarder putain garce ribaude cocu pucelle pucelage chaude ardeur rut saillir chevaucher coucher baiser foutre
couilles verge matrice menstrues urine pisser pissat chier peter pet vesse roter vomir dormir ronfler songe rever ensorceler charmer sort nouer denouer haine hair quitter
fuir suivre courir danser nue chemise jarretiere soulier epingle aiguille oreille bouche langue dent oeil yeux tetin teton nombril ventre cuisse genou ongle cheveu sang
sueur salive crachat lait oeuf oeufs poule coq chapon oie canard crapaud grenouille serpent couleuvre vipere lezard taupe souris chat chatte loup renard lievre lapin bouc
chevre mouton brebis agneau boeuf vache veau ane mulet jument poulain hirondelle passereau moineau corbeau hibou chouette tourterelle colombe estre teste mesme avoit seroit
faict nuict aultre soubs dict poinct scavoir coste dessus dessous parmy celuy luy moult pource cestuy ladite ledit susdit derechef incontinent tantost bientost aussitost
hareng harengs engraisser engraissee enrager enragee deranger derangee attacher attachee lier liee corde cordes cordeau cordon ficelle fort forte court courte tordre tordu
peser pesez pese partout dehors dedans devant derriere dessus aupres proche loin seche sec secher tremper frotter oindre graisser enduire chauffer bouillir cuire rotir
piquer piquez percer percez pendre pendez jeter jetez enterrer enterrez bruler brulez cendre cendres poudre fumier fiente crotte merde etron bouse""".split()
for w in OLD: M.LEX[w]=max(M.LEX.get(w,0),1.5e-6)
import json, os
if os.path.exists('oldlex.json'):
    _o=json.load(open('oldlex.json')); _n=0
    for w,c in _o['words'].items():
        if len(w)>=3:
            f=c/_o['total']
            if w not in M.LEX: _n+=1
            M.LEX[w]=max(M.LEX.get(w,0),f)
    print("period corpus words added that the modern list lacked:",_n)
def ear_spellings(w):
    out=set(); x=w
    rules=[('eau','o'),('au','o'),('ph','f'),('ch','sh'),('gu(?=[ei])','g'),('g(?=[ei])','j'),('qu','k'),('c(?=[ei])','s'),('ç','s'),('y','i'),('h(?!$)',''),('x$',''),('ai','e'),('ei','e'),('oeu','eu'),('ill','il')]
    def fin(s):
        s=re.sub(r'(.)\1',r'\1',s); v={s}
        for end in ('ent$','es$','er$','ez$','e$','s$','t$','d$','x$'):
            t=re.sub(end,'e' if end in('er$','ez$') else '',s)
            if len(t)>=3: v.add(t)
        return v
    out|=fin(w)
    for a,b in rules: x=re.sub(a,b,x)
    out|=fin(x); out|={re.sub('c','k',s) for s in list(out)}; out|={re.sub('en','an',s) for s in list(out)}|{re.sub('an','en',s) for s in list(out)}
    out.discard(w); return [s for s in out if len(s)>=3]
TR={}
def add(sp,cost,w):
    nd=TR
    for ch in sp: nd=nd.setdefault(ch,{})
    if '$' not in nd or cost<nd['$'][0]: nd['$']=(cost,w)
for w,f in M.LEX.items():
    c=-math.log(f)+2; add(w,c,w)
    if len(w)>=4:
        for sp in ear_spellings(w):
            if sp not in M.LEX: add(sp,c+1.5,w+'~')
M.TRIE=TR
# rotation slips: same kind of shape turned round
ROTG=[set("acegmoq")&set(x) for x in ()]
for grp in ("aemq","bfnr","cgko","dhlp","suxz","tvy"):
    for o in grp:
        for t in grp:
            if o!=t and M.SUB[o][t][0]>6.5: M.SUB[o][t]=(6.5,'turned')
if __name__=="__main__":
    rng=random.Random(6)
    JOBS=[("funekort","tête cheval …"),("pertotitousn","sur le passage de la … voulez"),("dhrengt","pour empêcher une femme … vous n'avez qu'à"),("qeseaj","2 coeurs … tête cheval"),
          ("hmetsedete","se faire d'un …"),("vengraaietpor","et pour … épingle ou aiguille"),("jnourlairepiter","sur l'oreille … un chien turc"),("efovtre","miel … vous en faites"),
          ("unlenen","un chien turc … de la merde"),("runvovlenquilniseiudfku","et sur … une femme qui"),("resscfvmm","un homme …"),("nrendreudlquundiffurqecieefurtetlesl","il faut …")]
    for s,ctx in JOBS:
        rd=M.readings(s,5); null=[]
        for _ in range(10):
            l=list(s); rng.shuffle(l); null.append(M.readings(''.join(l),1)[0][0]/len(s))
        z=(rd[0][0]/len(s)-np.mean(null))/np.std(null)
        print("\n%s   (context: %s)   chance %.2f +- %.2f   best is %+.1f sd from chance"%(s.upper(),ctx,np.mean(null),np.std(null),z))
        for c,p in rd:
            ops=[o for w,os in p for o in os]; print("   %5.2f  %-40s %s"%(c/len(s),' '.join(w for w,_ in p),'; '.join(ops) if ops else 'as drawn / by ear'))

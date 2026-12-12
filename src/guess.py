"""Best-guess words for the gaps, each checked against the drawn symbols: how many slips, of what kind,
and how that compares with fitting the same guess to random letters from the text."""
import random, sys, numpy as np
import mend as M
for grp in ("aemq","bfnr","cgko","dhlp","suxz","tvy"):
    for o in grp:
        for t in grp:
            if o!=t and M.SUB[o][t][0]>6.5: M.SUB[o][t]=(6.5,'turned')
INS,DEL,SWAP=3.0,6.0,3.5
def fit(obs,tar):
    n,m=len(obs),len(tar); D=[[0]*(m+1) for _ in range(n+1)]; B=[[None]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1): D[i][0]=D[i-1][0]+DEL; B[i][0]=('del',)
    for j in range(1,m+1): D[0][j]=D[0][j-1]+INS; B[0][j]=('ins',)
    for i in range(1,n+1):
        for j in range(1,m+1):
            o,t=obs[i-1],tar[j-1]
            if o=='#': sc,kind=0.0,'unknown mark'
            else: sc,kind=M.SUB[o][t]
            best=(D[i-1][j-1]+sc,('sub',kind)); 
            ic=1.0 if j>1 and tar[j-2]==t else INS
            c=D[i][j-1]+ic
            if c<best[0]: best=(c,('ins',))
            c=D[i-1][j]+DEL
            if c<best[0]: best=(c,('del',))
            if i>1 and j>1 and obs[i-1]==tar[j-2] and obs[i-2]==tar[j-1] and obs[i-1]!=obs[i-2]:
                c=D[i-2][j-2]+SWAP
                if c<best[0]: best=(c,('swap',))
            D[i][j],B[i][j]=best
    ops=[]; i,j=n,m
    while i>0 or j>0:
        b=B[i][j]
        if b[0]=='sub':
            if obs[i-1]!=tar[j-1]: ops.append("%s>%s %s"%(obs[i-1],tar[j-1],b[1]))
            i-=1;j-=1
        elif b[0]=='ins': ops.append("+%s"%tar[j-1]); j-=1
        elif b[0]=='del': ops.append("-%s"%obs[i-1]); i-=1
        else: ops.append("%s%s swapped"%(obs[i-2],obs[i-1])); i-=2;j-=2
    return D[n][m],ops[::-1]
src=open('grid.py').read(); exec(src[:src.index("TENT=[")].split("RUNS=[")[0])   # loads S (the stream)
TEXT=''.join(c for c in S if c.isalpha()); rng=random.Random(12)
G=[ # observed, guess as this writer would spell it, French, English
("qeseaj","qesecj","que sèche(z)","which you dry"),
("qeseaj","pesez","pesez","weigh"),
("qeseaj","qesoit","que ce soit","let it be"),
("funekort","eunekord","et une corde","and a rope"),
("funekort","dunekord","d'une corde","with a rope"),
("funekort","eunekourt","et une courte","and a short"),
("filttins","fildetin","fil d'étain","tin wire"),
("filttins","filsdun","fils d'un","son of a"),
("filttins","filetun","fil et un","thread and a"),
("tecu","turk","turc","Turkish"),("tecu","tetu","têtu","stubborn"),("tecu","tue","tué","killed"),
("pertotitousn","portesivousn","porte, si vous en","door, if you [want] some"),
("pertotitousn","personkevous","personne que vous","person whom you"),
("pertotitousn","persondontvous","personne dont vous","person of whom you"),
("pertotitousn","partoutouvous","partout où vous","wherever you"),
("dhrengt","detrensint","d'être enceinte","from being pregnant"),
("dhrengt","danjandre","d'engendrer","from conceiving"),
("dhrengt","dangroser","d'engrosser","from getting pregnant"),
("dhrengt","deranje","déranger","from disturbing"),
("dhrengt","dharange","d'haranguer","from nagging"),
("dhrengt","dechanje","de changer","from changing"),
("dhrengt","derendre","de rendre","from giving back"),
("dhrengt","detrompe","de tromper","from being unfaithful"),
("vengraai","venjera","venger (a)","avenge"),("vengraai","angrese","engraisser","fatten"),("vengraai","vangrai","vengerai","(I) will avenge"),
("jnourlairepiter","pourlafairepiser","pour la faire pisser","to make her/it piss"),
("jnourlairepiter","pourlafairepeter","pour la faire péter","to make her/it fart"),
("jnourlairepiter","pourlefairekiter","pour le faire quitter","to make him leave"),
("jnourlairepiter","unjourlairepeter","un jour ... ","one day ..."),
("unlenen","onlimet","on lui met","one puts on it"),("unlenen","unlavemen","un lavement","an enema"),("unlenen","unlinje","un linge","a cloth"),("unlenen","onlanduit","on l'enduit","one smears it"),
("fkunefemm","ekunefemm","et qu'une femme","and [if] a woman"),
("hmetsedete#dre","hometsedetendre","homme et se détendre","man and relax"),
("hmetsedete#dre","hometsedefendre","homme et se défendre","man and defend herself"),
("hmetsedete#dre","hometsefetandre","homme et se fait tendre","man and makes herself tender"),
("udlquun","udekelkun","ou de quelqu'un","or from someone"),
]
print("%-16s %-18s %-26s %5s %6s  %s"%("as drawn","guess (by ear)","French","cost","z","slips needed"))
last=None
for obs,tar,fr,en in G:
    if obs!=last: print(); last=obs
    c,ops=fit(obs,tar); L=len(obs); null=[]
    for _ in range(400):
        i=rng.randrange(len(TEXT)-L); w=list(TEXT[i:i+L]); rng.shuffle(w); null.append(fit(''.join(w),tar)[0])
    z=(c-np.mean(null))/np.std(null)
    print("%-16s %-18s %-26s %5.1f %+6.1f  %s"%(obs,tar,fr,c/L,z,', '.join(ops) or 'as drawn'))

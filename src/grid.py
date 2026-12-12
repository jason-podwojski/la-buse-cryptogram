import json, csv, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
rows=json.load(open('out/rows.json')); T=list(csv.reader(open('out/La Buse symbol transcription.csv', encoding='utf-8')))[1:]
img=cv2.cvtColor(cv2.imread('../data/la_ronciere_1934_plate_scan.png'),cv2.COLOR_BGR2RGB)
_FONTS={'':['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','DejaVuSans.ttf','segoeui.ttf','arial.ttf'],
        '-Bold':['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','DejaVuSans-Bold.ttf','segoeuib.ttf','arialbd.ttf'],
        '-Oblique':['/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf','DejaVuSans-Oblique.ttf','segoeuii.ttf','ariali.ttf']}
def font(sz,st=''):
    for name in _FONTS[st]:
        try: return ImageFont.truetype(name,sz)
        except OSError: pass
    return ImageFont.load_default(sz)
sym=[]   # per glyph: line, idx, char
for r,t in zip(rows,T):
    let=t[2]; ch=let if len(let)==1 else ('#' if 'comp' in let else '*')
    sym.append(dict(line=r['line'],idx=r['idx'],ch=ch,r=r))
S=''.join(s['ch'] for s in sym)
RUNS=[("unepairedepijontiresket2doeurs","unepairedepijontiresles2coeurs","une paire de pigeons, tirez les 2 cœurs","a pair of pigeons, pull out the 2 hearts"),
("tetecheral","tetecheval","tête [de] cheval ?","horse's head ?"),
("prenezunecullieredemielle","prenezunecuilleredemielle","prenez une cuillère de miel","take a spoonful of honey"),
("fousenfaitesuneongat","vousenfaitesuneongat","vous en faites un onguent","you make an ointment of it"),
("mettezsurkepataiedela","mettezsurlepasajedela","mettez sur le passage de la …","put it on the path of the …"),
("vpulezolvsprenez2letcassesurlechemin","voulezplusprenez2letcassesurlechemin","… voulez. Plus, prenez 2 [œufs ?] cassés sur le chemin","… you want. Next, take 2 [eggs ?] broken on the road"),
("ilfautqoeuttoitanoitiecouue","ilfautqueutsoitamoitiecouve","il faut que [ce] soit à moitié couvé","it must be half-brooded"),
("povrenpecgerunefemme","pourempecherunefemme","pour empêcher une femme …","to prevent a woman [from] …"),
("vousnavequavoussererladobaucgea","vousnavequavoussererladobauchea","vous n'avez qu'à vous serrer la débauchée","you need only hold the debauched woman close"),
("etpour","etpour","et pour …","and to …"),
("epingleoueiuileturloreil","epingleoueguilesurloreil","épingle ou aiguille sur l'oreille","pin or needle on the ear"),
("unchientupq","unchienturq","un chien turc ?","a Turkish dog ?"),
("delamerdebientecjeetsur","delamerdebiensecjeetsur","de la merde bien sèche et sur …","well-dried dung, and on …"),
("unefemmrqiveutsefairedun","unefemmrqiveutsefairedun","une femme qui veut se faire [aimer ?] d'un …","a woman who wants to make herself [loved ?] by a …"),
("dansduui","dansduvi","dans du vin","in wine"),
("oouqndormirunhomm","pourndormirunhomm","pour endormir un homme","to put a man to sleep"),
("plfaut","ilfaut","il faut ?","one must ?")]
TENT=[("aprejmez","apre_nez","(A) prenez …  [tentative]","(A) take …"),
("efovtre","efoutre","e(t) foutre ? ou outre, soufre  [tentative]","and semen ? or 'besides', 'sulphur'"),
("nourlaire","pourfaire","pour faire … ?  [tentative]","to make … ?"),
("nrendre","prendre","[en] prendre ?  [tentative]","take [some] ?"),
("lquun","lquun","[que]lqu'un ?  [tentative]","someone ?"),
("qeseaj","qesecj","que sèche(z)  [guess]","which you dry"),
("funekort","eunekord","et une corde ? ou courte  [guess]","and a rope ? or 'a short …'"),
("tousn","vousn","vous en  [guess]","you … some"),
("vengraai","vengraai","venger(ai) ?  [guess]","avenge ?"),
("fk","ek","et qu'  [guess]","and if"),
("hmetsedete#dre","hmetsedetendre","h(o)mme et se détendre ?  [guess]","man, and relax ?")]
WEAK=[("filttinshientecu","filttinshientecu","fil d'étain ?? chien têtu ??","tin wire ?? stubborn dog ??"),
("pertoti","pertoti","porte, si ? ou personne que ?","door, if ? or person whom ?"),
("dhrengt","dhrengt","d'haranguer ?? d'être enceinte ??","from nagging ?? from being pregnant ??"),
("etpor","etpor","et porte ?","and wear ?"),
("piter","piter","pisser ? péter ?","piss ? fart ?"),
("unlenen","unlenen","un lavement ??","an enema ??"),
("vovlenquil","voulenquil","voulant qu'il … ?","wanting him to … ?"),
("niseiud","niseiud","nuise ?? ne se … ??","harm ?? not … ??"),
("resscfvmm","resscfvmm","reste comme ?? (il faut)","it remains how ?? (one must)"),
("ud","ud","ou de ?","or from ?",2),
("diffurqecieefurtetlesl","diffurqecieefurtetlesl","différent que ceci ?? et … tout(es) les … ??","different from this ?? and … all the … ??")]
NSOLID=len(RUNS); NTENT=NSOLID+len(TENT); RUNS=RUNS+TENT+WEAK
runof=[None]*len(S); corr=list(S)
OCC={k:r[4] for k,r in enumerate(RUNS) if len(r)>4}; RUNS=[r[:4] for r in RUNS]
for k,(o,c,fr,en) in enumerate(RUNS):
    assert len(o)==len(c),o; i=S.find(o); assert i>=0,o
    if k in OCC:
        for _ in range(OCC[k]-1): i=S.find(o,i+1)
        assert i>=0,o
    else: assert S.find(o,i+1)<0,("dup",o)
    for j in range(len(o)): assert runof[i+j] is None,o; runof[i+j]=k; corr[i+j]=c[j]
CW,GH,LH,BH=66,66,30,50; LM,TOP=70,190; RH=GH+LH+BH+14
maxn=max(s['idx'] for s in sym); W=LM+maxn*CW+30; H=TOP+17*RH+70
im=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(im)
RED,PUR,ORG,GRN,GREY=(205,25,25),(110,50,170),(215,110,0),(20,110,60),(170,170,170)
BLU=(30,105,170)
def dash(x0,y0,x1,col,w=5,on=12,off=8):
    x=x0
    while x<x1: d.line([x,y0,min(x+on,x1),y0],fill=col,width=w); x+=on+off
d.text((LM,14),"La Buse cryptogram: symbol by symbol",font=font(30,'-Bold'),fill=(0,0,0))
d.text((LM,54),"Each cell is one drawn symbol cut from the scan, with its letter under La Roncière's key. Green bars mark runs that read as French, with a translation. Readings are proposals, not proof.",font=font(15),fill=(60,60,60))
x=LM; y=92
def leg(col,txt,fillc=None,wd=4):
    global x
    d.rectangle([x,y,x+34,y+34],outline=col,width=wd,fill=fillc); d.text((x+44,y+8),txt,font=font(15),fill=(0,0,0)); x+=44+int(d.textlength(txt,font=font(15)))+34
leg(RED,"not in the key, meaning unknown",(255,228,228)); leg(PUR,"not in the key, plain numeral 2",(240,230,250)); leg(GREY,"ordinary key symbol",None,1)
x=LM; y=140
d.text((x,y+6),"k→l",font=font(16,'-Bold'),fill=ORG); d.text((x+44,y+6),"letter as drawn → letter needed for the reading (a slip: usually a dot added or dropped)",font=font(15),fill=(0,0,0))
x+=44+int(d.textlength("letter as drawn → letter needed for the reading (a slip: usually a dot added or dropped)",font=font(15)))+34
d.line([x,y+16,x+34,y+16],fill=GRN,width=5); d.text((x+44,y+6),"run read as French",font=font(15),fill=(0,0,0)); x+=44+int(d.textlength("run read as French",font=font(15)))+34
dash(x,y+16,x+40,BLU); _t="tentative reading or context guess (few slips, not proven)"; d.text((x+50,y+6),_t,font=font(15),fill=(0,0,0)); x+=50+int(d.textlength(_t,font=font(15)))+34
dash(x,y+16,x+40,ORG,5,5,6); d.text((x+50,y+6),"gap-filler: plausible but weak guess",font=font(15),fill=(0,0,0))
cream=(238,226,196)
for n,s in enumerate(sym):
    r=s['r']; cx=LM+(s['idx']-1)*CW; cy=TOP+(s['line']-1)*RH
    if s['idx']==1: d.text((18,cy+18),str(s['line']),font=font(24,'-Bold'),fill=(120,120,120))
    unk=s['ch'] in '#*/'; num=s['ch']=='2'
    d.rectangle([cx+1,cy+1,cx+CW-2,cy+GH-2],fill=cream)
    crop=img[max(0,r['y0']-3):r['y1']+3,max(0,r['x0']-2):r['x1']+2]; sc=min(1.3,(CW-12)/crop.shape[1],(GH-12)/crop.shape[0])
    c=Image.fromarray(crop).resize((max(1,int(crop.shape[1]*sc)),max(1,int(crop.shape[0]*sc))),Image.LANCZOS)
    im.paste(c,(cx+(CW-c.width)//2,cy+(GH-c.height)//2))
    col=RED if unk else PUR if num else GREY
    d.rectangle([cx+1,cy+1,cx+CW-2,cy+GH-2],outline=col,width=5 if (unk or num) else 1)
    d.text((cx+4,cy+2),str(s['idx']),font=font(9),fill=(110,110,110))
    ly=cy+GH+3
    if unk:
        lab={'#':'?','*':'blot','/':'/ ?'}[s['ch']]
        if corr[n]!=s['ch']: lab='?→'+corr[n]; f=font(17,'-Bold'); d.text((cx+(CW-d.textlength(lab,font=f))/2,ly),lab,font=f,fill=RED)
    elif corr[n]!=s['ch']:
        lab="%s→%s"%(s['ch'],'–' if corr[n]=='_' else corr[n]); f=font(17,'-Bold'); d.text((cx+(CW-d.textlength(lab,font=f))/2,ly),lab,font=f,fill=ORG)
    else:
        f=font(19); d.text((cx+(CW-d.textlength(s['ch'],font=f))/2,ly-1),s['ch'],font=f,fill=PUR if num else (0,0,0))
# run bars
segs={}
for n,s in enumerate(sym):
    if runof[n] is not None: segs.setdefault((runof[n],s['line']),[]).append(s['idx'])
for k,(o,c,fr,en) in enumerate(RUNS):
    COL=GRN if k<NSOLID else BLU if k<NTENT else ORG
    parts=sorted([(ln,min(v),max(v)) for (kk,ln),v in segs.items() if kk==k]); main=max(parts,key=lambda p:p[2]-p[1])
    for ln,a,b in parts:
        x0=LM+(a-1)*CW+4; x1=LM+b*CW-4; yy=TOP+(ln-1)*RH+GH+LH+2
        (d.line([x0,yy,x1,yy],fill=COL,width=5) if k<NSOLID else dash(x0,yy,x1,COL) if k<NTENT else dash(x0,yy,x1,COL,5,5,6)); d.line([x0,yy-5,x0,yy+5],fill=COL,width=3); d.line([x1,yy-5,x1,yy+5],fill=COL,width=3)
        if (ln,a,b)==main:
            w=x1-x0; sz=17
            while sz>11 and max(d.textlength(fr,font=font(sz,'-Oblique')),d.textlength(en,font=font(sz,'-Bold')))>w: sz-=1
            d.text((x0,yy+7),fr,font=font(sz,'-Oblique'),fill=(70,70,70)); d.text((x0,yy+9+sz+2),en,font=font(sz,'-Bold'),fill=COL)
        else:
            t="(continues)" if (ln,a,b)<main else "(continued)"; t=t   # plain text only: arrow glyphs are missing from some Windows fonts
            d.text((x0,yy+7),t,font=font(12),fill=COL)
_c="Annotation, readings and layout © 2026 Jason Podwojski (jason.podwojski@outlook.com). Cryptogram symbols reproduced from the plate in C. de La Roncière, Le Flibustier mystérieux, 1934."
d.line([LM,H-52,W-30,H-52],fill=(190,190,190),width=1); d.text((LM,H-40),_c,font=font(16),fill=(70,70,70))
im.save('La Buse symbol grid.png'); print(im.size, "solid %.0f%%, +tentative %.0f%%, +weak %.0f%%"%(100*sum(x is not None and x<NSOLID for x in runof)/len(S),100*sum(x is not None and x<NTENT for x in runof)/len(S),100*sum(x is not None for x in runof)/len(S)))
print("still unmarked:",''.join(S[i] if runof[i] is None else '.' for i in range(len(S))).replace('.',' ').split())

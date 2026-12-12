"""Noisy-channel repair of the La Buse cleartext using pigpen geometry.
Splits the stream into (a) stretches explainable as French with plausible copying
errors and (b) the residue, then tests whether the residue hides anything."""
import math, random, sys, unicodedata, json
import numpy as np
from wordfreq import top_n_list, word_frequency

REAL = """aprè jmez une paire de pijon tiresket
2 doeurs sqeseaj tête cheral funekort
filttinshientecu prenez une cullière
de mielle ef ovtre fous en faites une ongat
mettez sur ke patai de la pertotitousn
vpulezolvs prenez 2 let cassé sur le che
min il faut qoe ut toit a noitie couue
povr en pecger une femme dhrengt vous n ave
eua vous serer la dobaucfea et pour ve
ngraai et por epingle oueiuileturlor
eiljn our la ire piter un chien tupqun
lenen de la mer de bien tecjeet sur ru
nvovl en quilnise iudf kuue femm rq
i veut se faire dun hmetsedete s/u dre
dans duui ooun dormir un homm r
esscfvmm / pl faut n rendre udlq
u un diffur qecieefurtetlesl"""

CONTROLS = {
 "recipe": "prenez une paire de pigeons tirez les deux coeurs et la tete d un cheval faites les secher au four et mettez en poudre prenez une cuillere de miel et du soufre vous en faites un onguent mettez sur le passage de la personne que vous voulez prenez deux oeufs casses sur le chemin il faut que ce soit a moitie couvert pour empecher une femme de vous oublier vous n avez qu a vous serrer la main et pour vous venger d un homme piquez une epingle dans la queue d un chien et jetez le dans la mer il faut dire trois fois ces paroles avant de dormir",
 "voyage": "le navire quitta le port au lever du soleil avec cent hommes a bord et des vivres pour trois mois le capitaine fit mettre le cap au sud vers les iles ou l on disait que les marchands portugais cachaient leur or pendant la nuit le vent tourna et la mer devint si forte que les matelots durent couper le grand mat au matin on vit une voile a l horizon et chacun prit ses armes en silence car personne ne savait si c etait un ami ou un ennemi qui venait vers nous",
}

def norm(s, keep=""):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if 'a' <= c <= 'z' or c in keep)

# ---------- pigpen geometry (La Ronciere key: AB CD EF / GH IJ KL / MN OP QR ; X: ST UV XY Z)
PAIRS = ["ab","cd","ef","gh","ij","kl","mn","op","qr","st","uv","xy"]
DOT = {}
for p in PAIRS: DOT[p[0]] = p[1]; DOT[p[1]] = p[0]
CLASSES = [[0,2,6,8],[1,3,5,7],[9,10,11]]          # corners, edges, X-cells (z = 4th X cell)
ROT = {c: set() for c in "abcdefghijklmnopqrstuvwxyz"}
for cl in CLASSES:
    for i in cl:
        for j in cl:
            if i != j:
                for d in (0, 1): ROT[PAIRS[i][d]].add(PAIRS[j][d])
for c in "stuvxy":
    if c in "sux": ROT[c].add('z'); ROT['z'].add(c)
HAND = [("i","l"),("n","u"),("f","s"),("c","e"),("a","o"),("r","t"),("u","v")]  # plaintext handwriting
C_DOT, C_HAND, C_ROT, C_JUNK, C_WORD = 2.5, 4.0, 5.5, 9.0, 2.0
MINRUN, TAU = 8, 3.4
CAND = {}
for c in ROT:
    d = {c: 0.0}
    for r in ROT[c]: d[r] = C_ROT
    for a, b in HAND:
        if c == a: d[b] = min(d.get(b, 99), C_HAND)
        if c == b: d[a] = min(d.get(a, 99), C_HAND)
    if c in DOT: d[DOT[c]] = C_DOT
    CAND[c] = sorted(d.items(), key=lambda x: x[1])

# ---------- lexicon trie
LEX = {}
for w in top_n_list('fr', 15000):
    n = norm(w)
    if not n: continue
    f = word_frequency(w, 'fr')
    if len(n) == 1 and n not in "ayldnjsmct": continue
    LEX[n] = LEX.get(n, 0) + f
TRIE = {}
for w, f in LEX.items():
    node = TRIE
    for ch in w: node = node.setdefault(ch, {})
    node['$'] = -math.log(f) + C_WORD + (4 if len(w) == 1 and w not in "ay" else 0)

def cap(L): return 0 if L <= 3 else 1 if L <= 6 else 2 if L <= 9 else 3

def matches(S, start):
    out = []
    def rec(node, i, cost, edits, word, maxsub):
        if '$' in node and i > start:
            L = i - start
            if edits <= cap(L) and not (L == 3 and maxsub > C_DOT):
                out.append((i, cost + node['$'], word, edits))
        if i >= len(S) or S[i] not in CAND: return
        for t, c in CAND[S[i]]:
            if t in node:
                e = edits + (c > 0)
                if e <= 3: rec(node[t], i + 1, cost + c, e, word + t, max(maxsub, c))
    rec(TRIE, start, 0.0, 0, "", 0.0)
    return out

def segment(S):
    n = len(S); best = [(0.0, None)] + [(1e18, None)] * n
    for i in range(n):
        b = best[i][0]
        if b >= 1e18: continue
        jc = 1.0 if S[i] in "2/" else C_JUNK
        if b + jc < best[i+1][0]: best[i+1] = (b + jc, (i, None, 0, jc))
        for j, c, w, e in matches(S, i):
            if b + c < best[j][0]: best[j] = (b + c, (i, w, e, c))
    toks, i = [], n
    while i:
        j, w, e, c = best[i][1]; toks.append((j, i, w, e, c)); i = j
    toks.reverse()
    R = [False] * len(toks); k = 0
    while k < len(toks):
        if toks[k][2] is None: k += 1; continue
        m = k
        while m < len(toks) and toks[m][2] is not None: m += 1
        L = sum(t[1] - t[0] for t in toks[k:m]); c = sum(t[4] for t in toks[k:m])
        if L >= MINRUN and c / L <= TAU:
            for q in range(k, m): R[q] = True
        k = m
    toks = [t[:4] for t in toks]
    return toks, R, best[n][0]

def residue_of(S, toks, R):
    return ''.join(S[a:b] for (a, b, w, e), r in zip(toks, R) if not r and S[a] not in "2/")

def ioc(s):
    n = len(s);
    if n < 2: return 0
    return sum(s.count(c) * (s.count(c) - 1) for c in set(s)) / (n * (n - 1))

DIG = set("aeioulmnr")
def corrupt(t, pdot, prand, rng):
    out = []
    for c in t:
        r = rng.random()
        if r < pdot and c in DOT: out.append(DOT[c])
        elif r < pdot + prand: out.append(rng.choice("abcdefghijklmnopqrstuvz"))
        else: out.append(c)
    return ''.join(out)

def stats(S):
    toks, R, cost = segment(S)
    res = residue_of(S, toks, R); n = sum(c.isalpha() for c in S)
    edits = sum(e for (a, b, w, e), r in zip(toks, R) if r)
    return dict(n=n, res_frac=len(res) / n, res_ioc=ioc(res), res_dig=sum(c in DIG for c in res) / max(1, len(res)),
                edits_per_100=100 * edits / max(1, n - len(res)), res=res), toks, R

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "real":
        lines = [norm(l, keep="2/") for l in REAL.split("\n")]
        S = ''.join(lines); st, toks, R = stats(S)
        bounds = np.cumsum([len(l) for l in lines]).tolist()
        out, ln, pos = [[]], 0, 0
        for (a, b, w, e), r in zip(toks, R):
            obs = S[a:b]
            piece = (w + ("" if obs == w else f"<{obs}>")) if r else obs.upper()
            while a >= bounds[ln]: ln += 1; out.append([])
            out[-1].append(piece)
        for k, l in enumerate(out): print(f"{k+1:2d}  " + ' '.join(l))
        print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in st.items()}))
        whole = norm(REAL); print("whole-text IoC", round(ioc(whole), 4), "digit-set share", round(sum(c in DIG for c in whole) / len(whole), 3))
    else:  # control sweep
        rng = random.Random(5)
        for name, txt in CONTROLS.items():
            t = norm(txt)
            for pdot, prand in [(0, 0), (.05, .02), (.10, .04), (.15, .06), (.20, .08), (.25, .10), (.30, .12)]:
                rs = [stats(corrupt(t, pdot, prand, rng))[0] for _ in range(1 if pdot == 0 else 6)]
                m = lambda k: np.mean([r[k] for r in rs])
                print(f"{name:7s} dot={pdot:.2f} rand={prand:.2f}  residue={m('res_frac'):.1%}  resIoC={m('res_ioc'):.3f}  resDigitShare={m('res_dig'):.2f}  edits/100={m('edits_per_100'):.1f}")

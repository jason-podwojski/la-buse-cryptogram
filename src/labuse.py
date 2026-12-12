import random, unicodedata, numpy as np, sys
from wordfreq import top_n_list, word_frequency

CLEAR = """aprè jmez une paire de pijon tiresket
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

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if 'a' <= c <= 'z')

A = 26
random.seed(0); np.random.seed(0)
# --- French quadgram model built from word-frequency list (no corpus needed)
words = top_n_list('fr', 30000)
freqs = np.array([word_frequency(w, 'fr') for w in words]); freqs /= freqs.sum()
rng = np.random.default_rng(1)
sample = rng.choice(len(words), size=400000, p=freqs)
corpus = norm(''.join(words[i] for i in sample))
idx = (np.frombuffer(corpus.encode(), np.uint8) - 97).astype(np.int64)
q = np.zeros(A**4)
np.add.at(q, ((idx[:-3]*A + idx[1:-2])*A + idx[2:-1])*A + idx[3:], 1)
Q = np.log((q + 0.01) / q.sum())

plain = norm(CLEAR)
P = (np.frombuffer(plain.encode(), np.uint8) - 97).astype(np.int64)

# --- encipher with a secret random key into abstract symbols 0..25
secret = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 7).permutation(A)
C = secret[P]

def score(key):  # key: cipher symbol -> plain letter
    p = key[C]
    return Q[((p[:-3]*A + p[1:-2])*A + p[2:-1])*A + p[3:]].sum()

# frequency-seeded hill climb with restarts
best_k, best_s = None, -1e18
for r in range(12):
    key = np.random.permutation(A); s = score(key); stale = 0
    while stale < 2500:
        i, j = random.sample(range(A), 2)
        key[i], key[j] = key[j], key[i]
        ns = score(key)
        if ns > s: s, stale = ns, 0
        else: key[i], key[j] = key[j], key[i]; stale += 1
    if s > best_s: best_s, best_k = s, key.copy()
    print(f"restart {r}: score {s:.0f}")

rec = ''.join(chr(97 + c) for c in best_k[C])
acc = np.mean(best_k[C] == P)
used = set(P.tolist())
keyacc = np.mean([best_k[secret[l]] == l for l in used])
print(f"\nchars recovered: {acc:.1%}   key letters correct: {keyacc:.1%} of {len(used)}")
print("true :", plain[:120]); print("solve:", rec[:120])

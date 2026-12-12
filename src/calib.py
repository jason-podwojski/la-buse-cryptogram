import random, repair as R, numpy as np
real = R.norm(R.REAL); rng = random.Random(3)
def frac(S): 
    st,_,_ = R.stats(S); return 1-st['res_frac']
shuf = []
for _ in range(8):
    l = list(real); rng.shuffle(l); shuf.append(''.join(l))
for tau in (3.0, 3.4, 3.8, 4.2, 4.6, 5.0):
    R.TAU = tau
    print(f"tau={tau}: real readable {frac(real):.1%} | shuffled {np.mean([frac(s) for s in shuf]):.1%} | clean recipe {frac(R.norm(R.CONTROLS['recipe'])):.1%} | clean voyage {frac(R.norm(R.CONTROLS['voyage'])):.1%}")

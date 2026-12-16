import numpy as np

rng = np.random.default_rng(1)
is_regular = rng.random(1000) < 0.3

def assign(n, seed=0):
    rng = np.random.default_rng(seed)
    in_treatment = np.zeros(n, dtype=bool)
    chosen = rng.choice(n, n // 2, replace=False)
    in_treatment[chosen] = True
    return in_treatment

groups = assign(1000)

for name, mask in [("Control", ~groups), ("Treatment", groups)]:
    print(name, "size:", mask.sum())
    print("Regulars:", round(is_regular[mask].mean() * 100, 1), "%")
import numpy as np

def cross_entropy(p, q):
    p = np.array(p, dtype=float)
    q = np.array(q, dtype=float)
    mask = q > 0
    return -np.sum(p[mask] * np.log2(q[mask]))

p = [0.25, 0.75]
q = [0.5, 0.5]

print(cross_entropy(p, q))
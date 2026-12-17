import numpy as np

def kl_divergence(p, q):
    p = np.array(p, dtype=float)
    q = np.array(q, dtype=float)
    mask = p > 0
    return np.sum(p[mask] * np.log2(p[mask] / q[mask]))

p = [0.4, 0.3, 0.2, 0.1]
q = [0.5, 0.3, 0.2, 0.0]

print(kl_divergence(p, q))
print(kl_divergence(q, p))
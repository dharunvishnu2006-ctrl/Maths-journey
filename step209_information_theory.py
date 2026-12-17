import numpy as np

def entropy(p):
    p = np.array(p, dtype=float)   # list -> NumPy array of floats
    p = p[p > 0]                   # drop zero probabilities (0 * log 0 counts as 0)
    return -np.sum(p * np.log2(p)) # minus the sum of p times log2 p

print(entropy([0.5, 0.25, 0.125, 0.125]))
print(entropy([0.25, 0.25, 0.25, 0.25]))
print(entropy([1.0, 0.0, 0.0, 0.0]))

def cross_entropy(p, q):
    p = np.array(p, dtype=float)
    q = np.array(q, dtype=float)
    mask = p > 0                                    # keep only outcomes that really happen
    return -np.sum(p[mask] * np.log2(q[mask]))

def kl_divergence(p, q):
    p = np.array(p, dtype=float)
    q = np.array(q, dtype=float)
    mask = p > 0
    return np.sum(p[mask] * np.log2(p[mask] / q[mask]))

p = [0.5, 0.25, 0.125, 0.125]
q = [0.25, 0.25, 0.25, 0.25]
print(cross_entropy(p, q))
print(kl_divergence(p, q))
print(cross_entropy(p, q) - entropy(p))
print(kl_divergence(p, p))
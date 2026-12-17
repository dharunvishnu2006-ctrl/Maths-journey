import numpy as np

def entropy(p):
    p = np.array(p, dtype=float)
    p = p[p > 0]
    return -np.sum(p * np.log2(p))

print(entropy([1/6]*6))
print(entropy([0.5, 0.1, 0.1, 0.1, 0.1, 0.1]))
print(np.log2(6))
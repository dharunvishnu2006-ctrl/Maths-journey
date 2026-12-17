import numpy as np
from scipy.stats import skew

rng = np.random.default_rng(0)

for n in [1, 2, 5, 30]:
    samples = rng.exponential(
        scale=30, size=(10000, n)
    )
    means = samples.mean(axis=1)
    print(n, round(skew(means), 2))
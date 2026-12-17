import numpy as np

def simulate_means(n, reps=10000, seed=0):
    rng = np.random.default_rng(seed)
    samples = rng.uniform(0, 60, size=(reps, n))
    return samples.mean(axis=1)

means = simulate_means(10)

print(round(means.mean(), 2))
print(round(means.std(), 2))
print(round(17.32 / np.sqrt(10), 2))
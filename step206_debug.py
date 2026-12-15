import numpy as np

def bootstrap_ci(data, n_boot=10000, conf=0.95, seed=42):
    rng = np.random.default_rng(seed)
    data = np.array(data)
    means = []
    for _ in range(n_boot):
        sample = rng.choice(data, size=len(data), replace=True)
        means.append(sample.mean())
    alpha = 1 - conf
    return np.percentile(means, [100 * alpha / 2, 100 * (1 - alpha / 2)])

cups = [112, 98, 105, 120, 101, 95, 110, 107]
print(bootstrap_ci(cups))
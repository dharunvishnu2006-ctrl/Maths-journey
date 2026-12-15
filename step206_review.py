import numpy as np

def bootstrap_diff_ci(a, b, n_boot=10000, conf=0.95, seed=42):

    a = np.array(a)
    b = np.array(b)

    if len(a) == 0 or len(b) == 0:
        raise ValueError("Groups cannot be empty")

    rng = np.random.default_rng(seed)

    diffs = []

    for _ in range(n_boot):
        sample_a = rng.choice(a, size=len(a), replace=True)
        sample_b = rng.choice(b, size=len(b), replace=True)

        diffs.append(np.mean(sample_a) - np.mean(sample_b))

    alpha = 1 - conf

    lower = np.percentile(diffs, alpha / 2 * 100)
    upper = np.percentile(diffs, (1 - alpha / 2) * 100)

    return lower, upper
old = [32, 35, 30, 38, 34, 36, 33, 31]
new = [29, 31, 28, 33, 30, 27, 32, 29]

print(bootstrap_diff_ci(old, new))    
import numpy as np

def bootstrap_ci(data, stat=np.mean, n_boot=10000,
                 conf=0.95, seed=42):
    rng = np.random.default_rng(seed)
    data = np.array(data)
    n = len(data)
    boot_stats = []

    for _ in range(n_boot):
        sample = rng.choice(data, size=n, replace=True)
        boot_stats.append(stat(sample))

    alpha = 1 - conf
    lo, hi = np.percentile(
        boot_stats, [100 * alpha / 2, 100 * (1 - alpha / 2)]
    )
    return lo, hi


cups = np.array([112, 98, 105, 120, 101, 95, 110, 107])

print("Mean:", np.round(bootstrap_ci(cups, np.mean), 2))
print("Median:", np.round(bootstrap_ci(cups, np.median), 2))

import numpy as np
from scipy import stats

def permutation_test(a, b, n_perm=10000, seed=42):

    a = np.asarray(a)
    b = np.asarray(b)

    if len(a) == 0 or len(b) == 0:
        raise ValueError("Groups cannot be empty")

    if n_perm <= 0:
        raise ValueError("n_perm must be positive")

    if not np.all(np.isfinite(a)) or not np.all(np.isfinite(b)):
        raise ValueError("Data must be finite")

    observed = abs(a.mean() - b.mean())

    combined = np.concatenate([a, b])
    n_a = len(a)

    rng = np.random.default_rng(seed)
    count = 0

    for _ in range(n_perm):
        shuffled = rng.permutation(combined)

        new_a = shuffled[:n_a]
        new_b = shuffled[n_a:]

        difference = abs(new_a.mean() - new_b.mean())

        if difference >= observed:
            count += 1

    return count / n_perm


# Generate route data
rng = np.random.default_rng(42)

old = rng.normal(30, 5, 40)
new = rng.normal(27, 5, 40)

# Run permutation test
p_perm = permutation_test(old, new)

# Compare with t-test
p_ttest = stats.ttest_ind(old, new).pvalue

print("Permutation p-value:", p_perm)
print("T-test p-value:", p_ttest)
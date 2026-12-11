import numpy as np
from scipy import stats

rng = np.random.default_rng(42)

trials = 1000
n = 30
alpha = 0.05

# World A: Both methods have mean 65
old_A = rng.normal(65, 12, (trials, n))
new_A = rng.normal(65, 12, (trials, n))

# World B: New method has mean 70
old_B = rng.normal(65, 12, (trials, n))
new_B = rng.normal(70, 12, (trials, n))

# Run independent t-tests
p_A = stats.ttest_ind(old_A, new_A, axis=1).pvalue
p_B = stats.ttest_ind(old_B, new_B, axis=1).pvalue

# Calculate detection rates
rate_A = np.mean(p_A < alpha) * 100
rate_B = np.mean(p_B < alpha) * 100

print("World A false positive rate:", rate_A, "%")
print("World B detection rate:", rate_B, "%")
print("World B miss rate:", 100 - rate_B, "%")
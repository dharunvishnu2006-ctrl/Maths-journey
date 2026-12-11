import numpy as np
from scipy import stats

rng = np.random.default_rng(7)

old_method = rng.normal(65, 12, 30)
new_method = rng.normal(70, 12, 30)

# H0: Both teaching methods have equal means.
# H1: The teaching methods have different means.

t, p = stats.ttest_ind(old_method, new_method)

print("Old mean:", old_method.mean())
print("New mean:", new_method.mean())
print("t-statistic:", t)
print("p-value:", p)

if p < 0.05:
    print("The new teaching method produces significantly different marks.")
else:
    print("There is insufficient evidence of a difference between the methods.")
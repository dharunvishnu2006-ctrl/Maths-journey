import numpy as np
from scipy.stats import ttest_ind

rng = np.random.default_rng(42)
old = rng.normal(30, 5, 40)
new = rng.normal(27, 5, 40)

print("old mean:", round(old.mean(), 2), " new mean:", round(new.mean(), 2))

t, p = ttest_ind(old, new)
print("old vs new: t =", round(t, 2), " p =", round(p, 4))

same = rng.normal(30, 5, 40)
t2, p2 = ttest_ind(old, same)
print("old vs old: t =", round(t2, 2), " p =", round(p2, 4))
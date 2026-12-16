from statsmodels.stats.power import tt_ind_solve_power

n = tt_ind_solve_power(effect_size=0.25, alpha=0.05, power=0.8)
print(round(n, 2))

import numpy as np
from scipy.stats import ttest_ind

rng = np.random.default_rng(7)
experiments, N, step = 1000, 500, 50
peek_alarms, final_alarms = 0, 0

for _ in range(experiments):
    a = rng.normal(30, 20, N)   # control
    b = rng.normal(30, 20, N)   # treatment: IDENTICAL, no real effect
    for k in range(step, N + 1, step):
        if ttest_ind(a[:k], b[:k]).pvalue < 0.05:
            peek_alarms += 1
            break
    if ttest_ind(a, b).pvalue < 0.05:
        final_alarms += 1

print("Peeking false alarms:", peek_alarms / experiments * 100, "%")
print("Final-only false alarms:", final_alarms / experiments * 100, "%")
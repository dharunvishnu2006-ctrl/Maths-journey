# Pattern: Power Analysis + Simulation + Monte Carlo Testing

import numpy as np
from scipy.stats import ttest_ind
from statsmodels.stats.power import tt_ind_solve_power
from math import ceil

# 1. Calculate effect size and sample size (round up)
d = 30 / 120

n = ceil(tt_ind_solve_power(
    effect_size=d,
    alpha=0.05,
    power=0.8
))

print("Sample size per group:", n)


# Random assignment function
def assign(n, seed=0):
    rng = np.random.default_rng(seed)
    groups = np.zeros(n, dtype=bool)
    chosen = rng.choice(n, n // 2, replace=False)
    groups[chosen] = True
    return groups


# 2. Run one A/B test
rng = np.random.default_rng(2026)
spending = rng.normal(400, 120, 2 * n)

groups = assign(2 * n, seed=2026)

control = spending[~groups]
treatment = spending[groups] + 30

result = ttest_ind(treatment, control)
difference = treatment.mean() - control.mean()

print("Observed difference:", round(difference, 2))
print("P-value:", round(result.pvalue, 4))
print("Decision:", "Significant" if result.pvalue < 0.05 else "Not significant")


# 3. Repeat 500 experiments
success = 0

for i in range(500):
    rng = np.random.default_rng(i)
    spending = rng.normal(400, 120, 2 * n)

    groups = assign(2 * n, seed=i)

    control = spending[~groups]
    treatment = spending[groups] + 30

    if ttest_ind(treatment, control).pvalue < 0.05:
        success += 1

print("Estimated power:", round(success / 500 * 100, 1), "%")
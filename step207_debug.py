import numpy as np
from scipy.stats import ttest_ind

rng = np.random.default_rng(5)
n = 506
lunch = rng.normal(300, 100, n // 2)
dinner = rng.normal(420, 100, n // 2)
spending = np.concatenate([lunch, dinner])

in_treatment = np.random.default_rng(5).permutation(n) >= n // 2

control = spending[~in_treatment]
treatment = spending[in_treatment]
print(round(treatment.mean() - control.mean(), 2), ttest_ind(treatment, control).pvalue)
import numpy as np
from scipy.stats import ttest_ind

def ab_decision(control, new, alpha=0.05):
    t, p = ttest_ind(control, new)

    if p >= alpha:
        return "Not enough evidence of a difference"

    if new.mean() > control.mean():
        return "New version is better"
    elif new.mean() < control.mean():
        return "New version is worse"
    else:
        return "No difference"

rng = np.random.default_rng(3)

control = rng.normal(100, 15, 50)
same = rng.normal(100, 15, 50)
better = rng.normal(112, 15, 50)
worse = rng.normal(88, 15, 50)

for name, g in [("same", same), ("better", better), ("worse", worse)]:
    print(name, ":", ab_decision(control, g))
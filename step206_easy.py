import numpy as np
from scipy import stats

def t_ci(data, conf=0.95):
    n = len(data)
    mean = np.mean(data)
    s = np.std(data, ddof=1)
    se = s / np.sqrt(n)
    t_star = stats.t.ppf((1 + conf) / 2, df=n-1)
    margin = t_star * se
    return mean - margin, mean + margin

cups = [112, 98, 105, 120, 101, 95, 110, 107]

lo, hi = t_ci(cups)
print(round(lo, 2), round(hi, 2))

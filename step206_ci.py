import numpy as np
from scipy import stats

rides = np.array([21, 27, 24, 20, 26, 25, 22, 28, 23, 24])
n = len(rides)
x_bar = rides.mean()
s = rides.std(ddof=1)
print(n, x_bar, round(s, 3))

se = s / np.sqrt(n)
t_star = stats.t.ppf(0.975, df=n - 1)
margin = t_star * se
print(round(se, 3), round(t_star, 3))
print("95% CI:", round(x_bar - margin, 2), round(x_bar + margin, 2))

rng = np.random.default_rng(42)
boot_means = []
for _ in range(10000):
    sample = rng.choice(rides, size=n, replace=True)
    boot_means.append(sample.mean())
boot_means = np.array(boot_means)
lo, hi = np.percentile(boot_means, [2.5, 97.5])
print("Bootstrap CI:", round(lo, 2), round(hi, 2))
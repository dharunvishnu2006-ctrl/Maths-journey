from scipy.stats import norm
import numpy as np

mu = 30
sigma = 4
x = 38

z = (x - mu) / sigma
left = norm.cdf(z)
right = 1 - left

print("z =", z)
print("left area =", round(left, 4))
print("right tail =", round(right, 4))
print("orders out of 1000 =", round(1000 * right, 1))

rng = np.random.default_rng(42)
times = rng.normal(60, 15, 10000)

z_scores = (times - times.mean()) / times.std()

for k in [1, 2, 3]:
    inside = np.mean(np.abs(z_scores) <= k)
    print(k, "sigma:", round(inside * 100, 2), "%")

print("mean of z:", round(z_scores.mean(), 4))
print("std of z:", round(z_scores.std(), 4))
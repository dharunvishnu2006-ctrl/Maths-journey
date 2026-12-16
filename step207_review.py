from scipy.stats import norm
from math import ceil

def required_n(mde, sigma, alpha=0.05, power=0.8):
    if mde <= 0 or sigma <= 0:
        raise ValueError("MDE and sigma must be positive")

    d = mde / sigma
    z_alpha = norm.ppf(1 - alpha / 2)
    z_beta = norm.ppf(power)

    n = 2 * (z_alpha + z_beta)**2 / d**2

    return ceil(n)

print("Zomato:", required_n(10, 50))
print("Chai:", required_n(5, 20))
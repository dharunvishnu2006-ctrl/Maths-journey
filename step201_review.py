from scipy.stats import norm

def middle_range(mu, sigma, share):

    # 1. Validate inputs
    if sigma <= 0:
        raise ValueError("Sigma must be positive")

    if not 0 < share < 1:
        raise ValueError("Share must be between 0 and 1")

    # 2. Calculate lower and upper percentiles
    lower = (1 - share) / 2
    upper = 1 - lower

    # 3. Calculate weights
    low = norm.ppf(lower, loc=mu, scale=sigma)
    high = norm.ppf(upper, loc=mu, scale=sigma)

    # 4. Return both values
    return low, high


# Main run
low, high = middle_range(1000, 8, 0.80)

print("Low:", low)
print("High:", high)

# 80% proof
distribution = norm(loc=1000, scale=8)
print("Proof:", distribution.cdf(high) - distribution.cdf(low))


# Edge-case tests
for test_mu, test_sigma, test_share in [
    (1000, 0, 0.80),
    (1000, 8, 1.2),
    (1000, 8, 0)
]:
    try:
        print(middle_range(test_mu, test_sigma, test_share))
    except ValueError as e:
        print("Error:", e)

import numpy as np
from scipy.stats import norm

mu = 1005
sigma = 4
total = 20000

# Calculate z-scores
z_low = (1000 - mu) / sigma
z_high = (1015 - mu) / sigma

# Calculate probabilities
low_prob = norm.cdf(z_low)
high_prob = 1 - norm.cdf(z_high)

# Expected rejected packets
low_rejected = low_prob * total
high_rejected = high_prob * total
total_rejected = low_rejected + high_rejected

print("Low rejected:", round(low_rejected))
print("High rejected:", round(high_rejected))
print("Formula total:", round(total_rejected))

# Simulation
rng = np.random.default_rng(42)
packets = rng.normal(mu, sigma, total)

rejected = np.sum((packets < 1000) | (packets > 1015))

print("Simulation total:", rejected)

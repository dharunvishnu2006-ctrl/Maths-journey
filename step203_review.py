import numpy as np

def over_stats(values, probs, balls):
    values = np.array(values)
    probs = np.array(probs)

    if balls < 0:
        raise ValueError("Balls cannot be negative")
    if not np.isclose(probs.sum(), 1):
        raise ValueError("Probabilities must add up to 1")
    if balls == 0:
        return 0, 0

    mean = np.sum(values * probs)
    variance = np.sum(values**2 * probs) - mean**2

    total_mean = balls * mean
    total_sd = np.sqrt(balls * variance)

    return total_mean, total_sd


values = [0, 1, 2, 4, 6]
probs = [0.4, 0.3, 0.1, 0.15, 0.05]

print("Theory:", over_stats(values, probs, 6))

# Simulation
rng = np.random.default_rng(42)
overs = rng.choice(values, size=(100000, 6), p=probs)
totals = overs.sum(axis=1)

print("Simulated mean:", totals.mean())
print("Simulated SD:", totals.std())

# Edge cases
print("Zero balls:", over_stats(values, probs, 0))

try:
    over_stats(values, probs, -1)
except ValueError as e:
    print("Negative balls:", e)

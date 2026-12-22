import numpy as np

def bayes_posterior(prior, sensitivity, specificity):
    false_positive_rate = 1 - specificity
    true_pos = sensitivity * prior
    false_pos = false_positive_rate * (1 - prior)
    return true_pos / (true_pos + false_pos)

print(f"Test 1: {bayes_posterior(0.01, 0.99, 0.95):.4f}")
print(f"Test 2: {bayes_posterior(0.01, 0.99, 0.99):.4f}")

rng = np.random.default_rng(42)
n = 1_000_000

sick = rng.random(n) < 0.01
roll = rng.random(n)
positive = np.where(sick, roll < 0.99, roll < 0.05)

print("Total positives:", positive.sum())
print("Sick among positives:", (sick & positive).sum())
print(f"P(sick | positive): {sick[positive].mean():.4f}")
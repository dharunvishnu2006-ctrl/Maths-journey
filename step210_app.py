import numpy as np

# PART (a): Sequential updating for 10 deliveries

deliveries = [1, 1, 0, 1, 1, 1, 1, 0, 1, 1]

# index 0 = reliable, index 1 = unreliable
prior = np.array([0.5, 0.5])

for delivery in deliveries:
    if delivery == 1:
        likelihood = np.array([0.9, 0.4])
    else:
        likelihood = np.array([0.1, 0.6])

    unnormalised = prior * likelihood
    evidence = unnormalised.sum()
    posterior = unnormalised / evidence

    prior = posterior
    print("P(reliable):", posterior[0])


# PART (b): Convergence simulation

np.random.seed(42)

# Simulate 50 deliveries from a reliable rider
deliveries = np.random.binomial(1, 0.9, 50)

# Start with a fresh prior
prior = np.array([0.5, 0.5])

for delivery in deliveries:
    if delivery == 1:
        likelihood = np.array([0.9, 0.4])
    else:
        likelihood = np.array([0.1, 0.6])

    unnormalised = prior * likelihood
    evidence = unnormalised.sum()
    posterior = unnormalised / evidence

    prior = posterior

print("Final P(reliable):", posterior[0])
import numpy as np

def bayes_update(prior, likelihood):
    unnormalised = prior * likelihood
    evidence = unnormalised.sum()

    if evidence == 0:
        raise ValueError("Evidence cannot be zero")

    posterior = unnormalised / evidence
    return posterior


# index 0 = fair, index 1 = biased
prior = np.array([0.6, 0.4])

# H likelihood: fair = 0.5, biased = 0.8
# T likelihood: fair = 0.5, biased = 0.2

flips = ["H", "H", "T"]

for flip in flips:
    if flip == "H":
        likelihood = np.array([0.5, 0.8])
    else:
        likelihood = np.array([0.5, 0.2])

    posterior = bayes_update(prior, likelihood)
    prior = posterior

    print("P(biased):", posterior[1])
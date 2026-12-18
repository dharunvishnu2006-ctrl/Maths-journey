import numpy as np

# index 0 = genuine, index 1 = fake
reviews = [1, 1, 1, 1]

prior = np.array([0.5, 0.5])

for review in reviews:
    if review == 1:
        likelihood = np.array([0.9, 0.3])
    else:
        likelihood = np.array([0.1, 0.7])

    unnormalised = prior * likelihood
    posterior = unnormalised / unnormalised.sum()

    prior = posterior
    print("P(genuine):", round(posterior[0], 4))
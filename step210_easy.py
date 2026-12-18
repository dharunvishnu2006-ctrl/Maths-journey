import numpy as np

prior = np.array([0.3, 0.7])
likelihood = np.array([0.6, 0.1])

unnormalised = prior * likelihood
evidence = unnormalised.sum()
posterior = unnormalised / evidence

print("Evidence:", evidence)
print("Posterior:", posterior)
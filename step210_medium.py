import numpy as np

# index 0 = in form
# index 1 = average
# index 2 = out of form

prior = np.array([0.2, 0.5, 0.3])
likelihood = np.array([0.6, 0.25, 0.1])

unnormalised = prior * likelihood
evidence = unnormalised.sum()
posterior = unnormalised / evidence

print("Evidence:", evidence)
print("Posterior:", posterior)
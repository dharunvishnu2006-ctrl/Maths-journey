import numpy as np

# hypotheses: index 0 = good shop, index 1 = bad shop
prior = np.array([0.5, 0.5])
likelihood_tasty = np.array([0.8, 0.3])   # P(tasty | good), P(tasty | bad)

unnormalised = likelihood_tasty * prior   # likelihood × prior, for each hypothesis
evidence = unnormalised.sum()             # P(tasty)
posterior = unnormalised / evidence       # rescale so the beliefs add to 1

print("Evidence:", evidence)
print("Posterior:", posterior)
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
singles = rng.exponential(scale=30, size=10000)
means = rng.exponential(scale=30, size=(10000, 36)).mean(axis=1)

print(round(singles.mean(), 2), round(singles.std(), 2))
print(round(means.mean(), 2), round(means.std(), 2))

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].hist(singles, bins=50)
ax[0].set_title("Single innings")
ax[1].hist(means, bins=50)
ax[1].set_title("Averages of 36 innings")
plt.show()
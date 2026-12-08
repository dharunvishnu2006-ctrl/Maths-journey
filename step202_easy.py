import numpy as np

mu = 60
sigma = 8
rng = np.random.default_rng(42)

marks = rng.normal(mu, sigma, 5000)

for k in [1, 2, 3]:
    low = mu - k * sigma
    high = mu + k * sigma

    inside = np.sum((marks >= low) & (marks <= high))

    print(f"{k} sigma: {low:.0f} to {high:.0f}")
    print("Students inside:", inside)

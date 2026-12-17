import numpy as np

def batch_z(batch, mu, sigma):
    if len(batch) == 0 or sigma <= 0:
        raise ValueError("Invalid batch or sigma")

    se = sigma / np.sqrt(len(batch))
    return (np.mean(batch) - mu) / se


def is_anomalous(batch, mu, sigma, threshold=3):
    if threshold <= 0:
        raise ValueError("Invalid threshold")

    return abs(batch_z(batch, mu, sigma)) > threshold


rng = np.random.default_rng(7)

normal = rng.exponential(200, 64)
slow = rng.exponential(300, 64)

for name, batch in [("Normal", normal), ("Slow", slow)]:
    z = batch_z(batch, 200, 200)
    result = is_anomalous(batch, 200, 200)

    print(name, round(z, 2), result)
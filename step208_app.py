import numpy as np

rng = np.random.default_rng(208)
sigma2 = 900
reps = 10000

for n in [1, 4, 9, 16, 25, 36, 100]:
    samples = rng.exponential(30, size=(reps, n))
    means = samples.mean(axis=1)

    simulated = means.var()
    theoretical = sigma2 / n
    ratio = simulated / theoretical

    print(n, round(simulated, 2),
          round(theoretical, 2), round(ratio, 3))
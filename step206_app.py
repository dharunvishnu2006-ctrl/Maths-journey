
import numpy as np
from scipy import stats

# ---------------------------------
# Function 1: T-based confidence interval
# ---------------------------------

def t_ci(data, conf=0.95):
    data = np.array(data)
    n = len(data)

    x_bar = np.mean(data)
    s = np.std(data, ddof=1)
    se = s / np.sqrt(n)

    t_star = stats.t.ppf(
        (1 + conf) / 2, df=n - 1
    )

    margin = t_star * se

    return x_bar - margin, x_bar + margin


# ---------------------------------
# Function 2: Bootstrap confidence interval
# ---------------------------------

def bootstrap_ci(data, n_boot=2000, conf=0.95, seed=42):
    data = np.array(data)
    n = len(data)

    rng_boot = np.random.default_rng(seed)
    boot_means = []

    for _ in range(n_boot):
        sample = rng_boot.choice(
            data, size=n, replace=True
        )
        boot_means.append(np.mean(sample))

    alpha = 1 - conf

    lo, hi = np.percentile(
        boot_means,
        [100 * alpha / 2, 100 * (1 - alpha / 2)]
    )

    return lo, hi


# ---------------------------------
# Part 1: T-based coverage
# ---------------------------------

rng = np.random.default_rng(0)

covered = 0
experiments = 1000

for _ in range(experiments):
    rides = rng.normal(25, 4, 10)

    lo, hi = t_ci(rides)

    if lo <= 25 <= hi:
        covered += 1

print("T-based coverage:",
      covered / experiments * 100, "%")


# ---------------------------------
# Part 2: Bootstrap coverage
# ---------------------------------

boot_covered = 0

for i in range(200):
    rides = rng.normal(25, 4, 10)

    lo, hi = bootstrap_ci(
        rides,
        n_boot=2000,
        seed=i
    )

    if lo <= 25 <= hi:
        boot_covered += 1

print("Bootstrap coverage:",
      boot_covered / 200 * 100, "%")


# ---------------------------------
# Part 3: Compare intervals at n=100
# ---------------------------------

rides_100 = rng.normal(25, 4, 100)

t_result = t_ci(rides_100)

boot_result = bootstrap_ci(
    rides_100,
    n_boot=2000,
    seed=42
)

print("T interval:", np.round(t_result, 2))
print("Bootstrap interval:", np.round(boot_result, 2))


# ---------------------------------
# Part 4: Edge-case tests
# ---------------------------------

print("Constant data:", t_ci([25] * 10))
print("Single value:", t_ci([25]))

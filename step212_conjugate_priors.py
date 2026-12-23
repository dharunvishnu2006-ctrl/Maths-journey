
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import beta as beta_dist


# PART 1: Beta-Binomial

def beta_update(alpha, beta, successes, failures):
    return alpha + successes, beta + failures


def beta_mean(alpha, beta):
    return alpha / (alpha + beta)


days = [1, 1, 1, 0]

for start in [(8, 2), (80, 20)]:
    alpha, beta = start

    for on_time in days:
        alpha, beta = beta_update(
            alpha, beta, on_time, 1 - on_time
        )

    print(
        f"{start} -> Beta({alpha}, {beta}), "
        f"mean {beta_mean(alpha, beta):.4f}"
    )


# PART 2: Brute-force Bayes

p = np.linspace(0.0005, 0.9995, 1000)
width = p[1] - p[0]

prior = beta_dist.pdf(p, 8, 2)
likelihood = p**3 * (1 - p)

posterior = prior * likelihood
posterior = posterior / (posterior.sum() * width)

exact = beta_dist.pdf(p, 11, 3)

print(f"Grid mean: {(p * posterior).sum() * width:.4f}")
print(f"Biggest gap: {np.abs(posterior - exact).max():.6f}")


# PART 3: Watch the belief sharpen

rng = np.random.default_rng(7)
results = rng.random(200) < 0.90

alpha, beta = 8, 2

for day, on_time in enumerate(results, start=1):
    alpha, beta = beta_update(
        alpha, beta, int(on_time), int(not on_time)
    )

    if day in (1, 10, 50, 200):
        spread = beta_dist.std(alpha, beta)

        print(
            f"Day {day}: Beta({alpha}, {beta}), "
            f"mean {beta_mean(alpha, beta):.4f}, "
            f"spread {spread:.4f}"
        )

        plt.plot(
            p,
            beta_dist.pdf(p, alpha, beta),
            label=f"Day {day}"
        )

plt.axvline(0.90, linestyle="--", label="True rate")
plt.legend()
plt.savefig("step212_posterior.png")
plt.show()

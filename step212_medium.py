from scipy.stats import gamma as gamma_dist

def gamma_update(alpha, beta, events, hours):
    return alpha + events, beta + hours


def gamma_mean(alpha, beta):
    return alpha / beta


alpha, beta = 4, 2

readings = [(3, 1), (7, 2), (2, 0.5)]

for events, hours in readings:
    alpha, beta = gamma_update(alpha, beta, events, hours)
    print(
        f"Gamma({alpha}, {beta}), "
        f"mean = {gamma_mean(alpha, beta):.4f}"
    )

scipy_mean = gamma_dist.mean(alpha, scale=1/beta)

print("My mean:", gamma_mean(alpha, beta))
print("SciPy mean:", scipy_mean)

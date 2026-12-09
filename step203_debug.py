
import numpy as np

def portfolio_risk(values_a, probs_a, values_b, probs_b, w):
    mean_a = np.sum(values_a * probs_a)
    mean_b = np.sum(values_b * probs_b)

    var_a = np.sum(values_a**2 * probs_a) - mean_a**2
    var_b = np.sum(values_b**2 * probs_b) - mean_b**2

    mean = w * mean_a + (1 - w) * mean_b
    var = w**2 * var_a + (1 - w)**2 * var_b

    return mean, np.sqrt(var)


s = np.array([-10, 5, 20])
sp = np.array([0.3, 0.4, 0.3])

g = np.array([-2, 6])
gp = np.array([0.5, 0.5])

print(portfolio_risk(s, sp, g, gp, 0.0))
print(portfolio_risk(s, sp, g, gp, 1.0))
print(portfolio_risk(s, sp, g, gp, 0.5))

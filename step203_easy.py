
import numpy as np

def ev_var(values, probs):
    values = np.array(values)
    probs = np.array(probs)

    if not np.isclose(probs.sum(), 1.0):
        raise ValueError("Probabilities must add up to 1")

    ev = np.sum(values * probs)
    var = np.sum(values**2 * probs) - ev**2
    sigma = np.sqrt(var)

    return ev, var, sigma


# Fair die
values = [1, 2, 3, 4, 5, 6]
probs = [1/6] * 6

print("Fair die:", ev_var(values, probs))

# Bad probabilities
try:
    print(ev_var(values, [0.2] * 6))
except ValueError as e:
    print("Error:", e)

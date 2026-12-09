import numpy as np

tips = np.array([0, 20, 50])
probs = np.array([0.5, 0.3, 0.2])

ev = np.sum(tips * probs)
print("Formula E[X]:", ev)

rng = np.random.default_rng(42)
orders = rng.choice(tips, size=10000, p=probs)

print("Simulated average:", round(orders.mean(), 2))
print("First 10 tips:", orders[:10])

X1 = rng.choice(tips, size=100000, p=probs)
X2 = rng.choice(tips, size=100000, p=probs)

print("Mean of 3X1 + 2X2:", round(np.mean(3 * X1 + 2 * X2), 2))

T1 = X1 + X2
T2 = X1 + X1

print("Var of T1 (independent):", round(np.var(T1), 1))
print("Var of T2 (same tip twice):", round(np.var(T2), 1))
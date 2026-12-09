
import numpy as np

# Calculate expected value, variance and standard deviation
def ev_var(values, probs):
    values = np.array(values)
    probs = np.array(probs)

    if not np.isclose(probs.sum(), 1):
        raise ValueError("Probabilities must add up to 1")

    ev = np.sum(values * probs)
    var = np.sum(values**2 * probs) - ev**2
    return ev, var, np.sqrt(var)


# Define stock and gold return distributions
stock_values = [-10, 5, 20]
stock_probs = [0.3, 0.4, 0.3]

gold_values = [-2, 6]
gold_probs = [0.5, 0.5]

# Calculate statistics from tables
stock_ev, stock_var, stock_sd = ev_var(stock_values, stock_probs)
gold_ev, gold_var, gold_sd = ev_var(gold_values, gold_probs)

print("Stock:", stock_ev, stock_var, stock_sd)
print("Gold:", gold_ev, gold_var, gold_sd)

# Calculate portfolio return and risk
def portfolio(w):
    if not 0 <= w <= 1:
        raise ValueError("Weight must be between 0 and 1")

    mean = w * stock_ev + (1-w) * gold_ev
    var = w**2 * stock_var + (1-w)**2 * gold_var
    return mean, np.sqrt(var)


# Test weights from 0 to 1
results = []

for w in np.arange(0, 1.01, 0.1):
    mean, sd = portfolio(round(w, 1))
    results.append((round(w, 1), mean, sd))
    print(f"w={w:.1f}: Mean={mean:.2f}%, SD={sd:.2f}%")

# Find lowest-risk weight
best = min(results, key=lambda x: x[2])
print("Lowest risk:", best)

# Simulation at w=0.5
rng = np.random.default_rng(42)
n = 100000

stock = rng.choice(stock_values, n, p=stock_probs)
gold = rng.choice(gold_values, n, p=gold_probs)

returns = 0.5 * stock + 0.5 * gold

print("Simulation mean:", returns.mean())
print("Simulation SD:", returns.std())
print("Theoretical:", portfolio(0.5))

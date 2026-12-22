def bayes_posterior(prior, sensitivity, specificity):
    fp = 1 - specificity
    tp = sensitivity * prior
    false_pos = fp * (1 - prior)
    return tp / (tp + false_pos)


# Part 1: Base rate comparison
rates = [0.001, 0.01, 0.05, 0.10, 0.50]

print("Base Rate | Posterior")

for rate in rates:
    result = bayes_posterior(rate, 0.99, 0.95)
    print(f"{rate:.3%}    | {result:.4f}")


# Part 2: Check the 50% posterior base rate
base_rate = 0.05 / 1.04

print("\n50% Posterior Check:")
print(f"Base rate: {base_rate:.4%}")
print(f"Posterior: {bayes_posterior(base_rate, 0.99, 0.95):.4f}")
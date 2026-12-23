def beta_update(alpha, beta, successes, failures):
    return alpha + successes, beta + failures


def beta_mean(alpha, beta):
    return alpha / (alpha + beta)


# Prior belief
alpha, beta = 1, 99

print("Prior mean:", beta_mean(alpha, beta))

# 500 transactions: 12 fraud, 488 non-fraud
alpha, beta = beta_update(alpha, beta, 12, 488)

print("Posterior:", f"Beta({alpha}, {beta})")
print("Posterior mean:", beta_mean(alpha, beta))

# Raw weekly fraud rate
print("Raw fraud rate:", 12 / 500)

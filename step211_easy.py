def bayes_posterior(prior, sensitivity, specificity):
    fp = 1 - specificity
    tp = sensitivity * prior
    false_pos = fp * (1 - prior)
    return tp / (tp + false_pos)

dengue = bayes_posterior(0.05, 0.90, 0.90)
print(f"Dengue: {dengue:.4f}")
print(f"False alarm: {1-dengue:.4f}")
def bayes_posterior(prior, sensitivity, specificity):
    if not 0 <= prior <= 1:
        raise ValueError("Invalid prior")
    if not 0 <= sensitivity <= 1:
        raise ValueError("Invalid sensitivity")
    if not 0 <= specificity <= 1:
        raise ValueError("Invalid specificity")

    false_positive_rate = 1 - specificity
    true_pos = sensitivity * prior
    false_pos = false_positive_rate * (1 - prior)
    total = true_pos + false_pos

    if total == 0:
        raise ValueError("No positive alerts")

    return true_pos / total


groups = {
    "Old": 0.0005,
    "Regular": 0.001,
    "New": 0.005
}

sensitivity = 0.80
false_positive_rate = 0.01
specificity = 1 - false_positive_rate
n = 100000

results = {}

for name, prior in groups.items():
    fraud = n * prior
    genuine = n - fraud

    fraud_alerts = fraud * sensitivity
    genuine_alerts = genuine * false_positive_rate
    total_alerts = fraud_alerts + genuine_alerts

    posterior = bayes_posterior(
        prior, sensitivity, specificity
    )

    results[name] = posterior

    print(f"\n{name} Group")
    print(f"Fraud probability: {posterior:.4f}")
    print(f"Total alerts: {total_alerts:.0f}")
    print(f"Real fraud alerts: {fraud_alerts:.0f}")


blocked = [
    name for name, probability in results.items()
    if probability > 0.50
]

print("\nDecision:")

if blocked:
    print("Auto-block:", blocked)
    print("Reason: More than 50% of alerts are genuine fraud.")
else:
    print("Auto-block: None")
    print("Reason: All groups require manual review.")
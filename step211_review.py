def alert_trust(records):

    if not records:
        raise ValueError("Empty records")

    total = len(records)
    attacks = sum(is_attack for is_attack, alerted in records)
    genuine = total - attacks

    true_alerts = sum(
        is_attack and alerted for is_attack, alerted in records
    )
    false_alerts = sum(
        not is_attack and alerted for is_attack, alerted in records
    )

    total_alerts = true_alerts + false_alerts

    if attacks == 0:
        raise ValueError("No attacks to calculate sensitivity")

    if genuine == 0:
        raise ValueError("No genuine records to calculate specificity")

    if total_alerts == 0:
        raise ValueError("No alerts to calculate probability")

    prior = attacks / total
    sensitivity = true_alerts / attacks
    specificity = (genuine - false_alerts) / genuine

    false_positive_rate = 1 - specificity

    denominator = (
        sensitivity * prior
        + false_positive_rate * (1 - prior)
    )

    if denominator == 0:
        raise ValueError("Bayes denominator is zero")

    bayes_result = sensitivity * prior / denominator
    direct_result = true_alerts / total_alerts

    return bayes_result, direct_result


# Edge-case tests
edge_cases = [
    [],
    [(False, False)],
    [(True, False)],
    [(True, True)]
]

for case in edge_cases:
    try:
        print(alert_trust(case))
    except ValueError as error:
        print("Error:", error)


# Main test
records = (
    [(True, True)] * 8
    + [(True, False)] * 2
    + [(False, True)] * 30
    + [(False, False)] * 160
)

print("Main result:", alert_trust(records))
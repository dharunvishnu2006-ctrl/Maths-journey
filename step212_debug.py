
def track_days(days):
    alpha, beta = 1, 99

    frauds, genuine = 0, 0

    for day_frauds, day_genuine in days:
        frauds += day_frauds
        genuine += day_genuine

        alpha += day_frauds
        beta += day_genuine

    assert alpha + beta == 100 + frauds + genuine

    return alpha, beta


alpha, beta = track_days([(2, 98), (0, 100), (1, 99)])

print(f"Beta({alpha}, {beta}), mean {alpha / (alpha + beta):.4f}")

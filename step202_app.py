import numpy as np
from scipy.stats import norm


# Detect unusual electricity readings
def detect_anomalies(readings):

    # Check empty list
    if len(readings) == 0:
        return []

    readings = np.asarray(readings, dtype=float)

    # Check NaN and infinity
    if not np.all(np.isfinite(readings)):
        raise ValueError("Invalid readings")

    # Calculate mean and standard deviation
    mu = np.mean(readings)
    sigma = np.std(readings)

    # Check zero standard deviation
    if sigma == 0:
        return []

    # Standardize readings
    z_scores = (readings - mu) / sigma

    flagged = []

    # Find readings beyond 3 standard deviations
    for i, z in enumerate(z_scores):
        if abs(z) > 3:
            probability = 2 * norm.cdf(-abs(z))

            flagged.append(
                (i, readings[i], z, probability)
            )

    return flagged


# Generate electricity readings
rng = np.random.default_rng(42)

usage = rng.normal(12, 2, 365)
usage[[40, 150, 300]] = [25, 1, 22]


# Main results
print("Flagged days:")

results = detect_anomalies(usage)

for day, units, z, probability in results:
    print(
        "Day:", day,
        "Usage:", round(units, 2),
        "Z-score:", round(z, 2),
        "Probability:", round(probability, 6)
    )


# Check standardized values
z_scores = (usage - usage.mean()) / usage.std()

print("Mean of z-scores:", round(z_scores.mean(), 4))
print("Std of z-scores:", round(z_scores.std(), 4))


# Edge-case tests
tests = [
    [],
    [12],
    [12, 12, 12],
    [12, np.nan, 15]
]

print("\nEdge-case tests:")

for i, test in enumerate(tests, start=1):
    try:
        print("Test", i, ":", detect_anomalies(test))
    except ValueError as error:
        print("Test", i, ":", error)

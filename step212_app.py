
import random


# Beta update functions
def beta_update(alpha, beta, successes, failures):
    return alpha + successes, beta + failures


def beta_mean(alpha, beta):
    return alpha / (alpha + beta)


# Track merchants without storing old transactions
def track_merchants(stream):
    merchants = {}

    for merchant, is_fraud in stream:

        # Validate input
        if is_fraud not in (0, 1):
            raise ValueError("is_fraud must be 0 or 1")

        # Initialize new merchant
        if merchant not in merchants:
            merchants[merchant] = [1, 99]

        alpha, beta = merchants[merchant]

        # Update belief
        merchants[merchant] = list(
            beta_update(alpha, beta, is_fraud, 1 - is_fraud)
        )

    results = {}

    print("Merchant results:")

    for merchant, (alpha, beta) in merchants.items():

        # Recover observed counts from prior-adjusted counts
        frauds = alpha - 1
        non_frauds = beta - 99
        total = frauds + non_frauds

        mean = beta_mean(alpha, beta)
        raw = frauds / total

        posterior_flag = mean > 0.03
        raw_flag = raw > 0.03

        results[merchant] = {
            "beta": (alpha, beta),
            "mean": mean,
            "raw": raw,
            "posterior_flag": posterior_flag,
            "raw_flag": raw_flag
        }

        print(
            f"{merchant}: Beta({alpha},{beta}), "
            f"mean={mean:.4%}, "
            f"raw={raw:.4%}, "
            f"flagged={posterior_flag}"
        )

    # Compare raw and posterior decisions
    disagreements = [
        merchant
        for merchant, data in results.items()
        if data["raw_flag"] != data["posterior_flag"]
    ]

    if disagreements:
        print(
            "\nRaw vs posterior disagreement:",
            ", ".join(disagreements)
        )
    else:
        print("\nNo disagreement.")

    return results


# Main transaction stream
stream = (
    [("A", 0)] * 198 + [("A", 1)] * 2
    + [("B", 1)] * 1
    + [("C", 0)] * 282 + [("C", 1)] * 18
)


# TEST 1: Empty stream
print("\nTEST 1: Empty stream")
track_merchants([])


# TEST 2: No fraud
print("\nTEST 2: No fraud")
track_merchants([("A", 0)])


# TEST 3: Single fraud
print("\nTEST 3: Single fraud")
track_merchants([("A", 1)])


# TEST 4: Invalid value
print("\nTEST 4: Invalid value")

try:
    track_merchants([("A", 2)])
except ValueError as error:
    print("Caught:", error)


# TEST 5: Main stream
print("\nTEST 5: Main stream")

stream1 = list(stream)
random.Random(1).shuffle(stream1)

results1 = track_merchants(stream1)


# TEST 6: Different shuffle seed
print("\nTEST 6: Different shuffle seed")

stream2 = list(stream)
random.Random(42).shuffle(stream2)

results2 = track_merchants(stream2)


# Final comparison
print("\nFINAL CHECK")

print("Same final beliefs:", results1 == results2)

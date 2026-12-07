import numpy as np
from scipy.stats import norm

def promise_time(times, max_late_rate):

    # 1. Check empty list
    if len(times) == 0:
        raise ValueError("Delivery times cannot be empty")

    # 2. Check late rate
    if not 0 < max_late_rate < 1:
        raise ValueError("Late rate must be between 0 and 1")

    # 3. Fit Normal distribution
    mu, sigma = norm.fit(times)

    # 4. Check standard deviation
    if sigma <= 0:
        raise ValueError("Standard deviation must be positive")

    # 5. Calculate on-time percentage
    on_time = 1 - max_late_rate

    # 6. Calculate promise time
    return norm.ppf(on_time, loc=mu, scale=sigma)


times = [28, 34, 31, 25, 38, 29, 33, 27, 36, 30,
         32, 24, 35, 29, 31, 40, 26, 33, 30, 28]

# Main results
mu, sigma = norm.fit(times)

print("Fitted mean:", mu)
print("NumPy mean:", np.mean(times))

print("Fitted std:", sigma)
print("NumPy std:", np.std(times))

print("Promise time:", promise_time(times, 0.05))


# Test 1: Empty list
try:
    print(promise_time([], 0.05))
except ValueError as e:
    print("Empty list:", e)


# Test 2: Negative late rate
try:
    print(promise_time(times, -0.05))
except ValueError as e:
    print("Negative rate:", e)


# Test 3: Zero standard deviation
try:
    print(promise_time([30], 0.05))
except ValueError as e:
    print("Zero std:", e)

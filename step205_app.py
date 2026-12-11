import numpy as np
from scipy.stats import chi2_contingency

# Step 1: Create observed table
observed = np.array([
    [30, 470],
    [25, 275],
    [45, 155]
])

alpha = 0.05

# Step 2: Check edge cases
if observed.ndim != 2 or np.any(observed < 0):
    raise ValueError("Invalid contingency table")

if observed.sum() == 0:
    raise ValueError("Empty table")

if np.any(observed.sum(axis=0) == 0):
    raise ValueError("Zero column total")

if np.any(observed.sum(axis=1) == 0):
    raise ValueError("Zero row total")

# Step 3: Run chi-square test
chi2, p, dof, expected = chi2_contingency(observed)

# Step 4: Check expected frequencies
print("Expected frequencies:")
print(expected)

if np.any(expected < 5):
    print("Warning: Expected frequency below 5")

# Step 5: Print results
print("Chi-square:", chi2)
print("P-value:", p)
print("Degrees of freedom:", dof)

# Step 6: Business decision
if p < alpha:
    print("Payment method is associated with cancellations.")
else:
    print("Insufficient evidence of an association.")
from statsmodels.stats.power import tt_ind_solve_power

# Part 1: MDE = ₹2.50
d1 = 2.50 / 20

n = tt_ind_solve_power(
    effect_size=d1,
    alpha=0.05,
    power=0.8
)

print("Required per group:", round(n, 2))

# Part 2: MDE = ₹5, only 100 per group
d2 = 5 / 20

power = tt_ind_solve_power(
    effect_size=d2,
    alpha=0.05,
    nobs1=100
)

print("Actual power:", round(power, 3))

# Decision
print("Decision: Collect more customers before testing.")
from scipy.stats import expon, beta

# Part 1: Ambulance desk
gap = expon(scale=1/6)

print(gap.cdf(5/60))
print(1 - gap.cdf(15/60))

# Part 2: Restaurants
A = beta(4, 1)
B = beta(91, 11)

print(1 - A.cdf(0.8))
print(1 - B.cdf(0.8))

from scipy.stats import uniform
from scipy.stats import norm
from scipy.stats import expon

bus = uniform(loc=0, scale=10)

print(bus.pdf(4))
print(bus.cdf(6))
print(bus.cdf(6) - bus.cdf(4))

ride = norm(loc=30, scale=5)

print(ride.pdf(30))
print(ride.cdf(30))
print(ride.ppf(0.975))

lam = 2
gap = expon(scale=1/lam)

print(gap.cdf(1))
print(gap.mean())

waits = gap.rvs(size=10000, random_state=42)
print(waits.mean())
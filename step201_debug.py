from scipy.stats import uniform, expon, norm

courier = uniform(loc=20, scale=30)
print("Courier:", courier.cdf(35))

calls = expon(scale=1/12)
print("Next call:", calls.cdf(10/60))

parcel = norm(loc=500, scale=20)
print("90th percentile:", parcel.ppf(0.90))
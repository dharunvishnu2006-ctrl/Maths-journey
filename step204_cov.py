import numpy as np

x = np.array([2, 4, 6, 8])
y = np.array([50, 60, 75, 95])

print("np.cov:", np.cov(x, y)[0, 1])
print("np.corrcoef:", round(np.corrcoef(x, y)[0, 1], 4))
print("corr, marks x 10:", round(np.corrcoef(x, y * 10)[0, 1], 4))

print(np.cov(x, y))
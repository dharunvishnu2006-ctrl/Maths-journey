
import numpy as np

def my_cov(x, y):
    if len(x) != len(y):
        raise ValueError("Lists must have equal lengths")

    mx = sum(x) / len(x)
    my = sum(y) / len(y)

    return sum((a-mx)*(b-my) for a, b in zip(x, y)) / len(x)


def my_corr(x, y):
    if len(x) != len(y):
        raise ValueError("Lists must have equal lengths")

    sx = np.sqrt(my_cov(x, x))
    sy = np.sqrt(my_cov(y, y))

    if sx == 0 or sy == 0:
        return float("nan")  # Correlation undefined when SD is zero

    return my_cov(x, y) / (sx * sy)


x = [2, 4, 6, 8]
y = [50, 60, 75, 95]

print("My covariance:", my_cov(x, y))
print("NumPy covariance:", np.cov(x, y, bias=True)[0, 1])

print("My correlation:", round(my_corr(x, y), 4))
print("NumPy correlation:", round(np.corrcoef(x, y)[0, 1], 4))

print("Constant Y:", my_corr([1, 2, 3], [5, 5, 5]))

try:
    my_corr([1, 2], [3, 4, 5])
except ValueError as e:
    print("Length error:", e)

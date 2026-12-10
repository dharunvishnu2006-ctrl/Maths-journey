import numpy as np
from scipy.stats import spearmanr

def ranks(values):
    values = np.asarray(values)
    order = np.argsort(values)
    result = np.empty(len(values), dtype=float)

    i = 0
    while i < len(values):
        j = i
        while j + 1 < len(values) and values[order[j+1]] == values[order[i]]:
            j += 1

        avg_rank = (i + 1 + j + 1) / 2
        result[order[i:j+1]] = avg_rank
        i = j + 1

    return result

def my_spearman(x, y):
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Lists must have equal length >= 2")

    rx, ry = ranks(x), ranks(y)

    sx = np.sqrt(np.mean((rx-rx.mean())**2))
    sy = np.sqrt(np.mean((ry-ry.mean())**2))

    if sx == 0 or sy == 0:
        return float("nan")

    return np.mean((rx-rx.mean())*(ry-ry.mean())) / (sx*sy)


# Test 1: Cubes
x1 = np.arange(1, 6)
y1 = x1**3

# Test 2: Typo
x2 = np.arange(1, 9)
y2 = np.array([40, 45, 52, 580, 63, 70, 76, 82])

# Test 3: Ties
x3 = [3, 7, 7, 9]
y3 = [1, 2, 2, 4]

for i, (x, y) in enumerate([(x1,y1), (x2,y2), (x3,y3)], 1):
    mine = my_spearman(x, y)
    scipy = spearmanr(x, y).statistic
    print(f"Test {i}: My={mine:.4f}, SciPy={scipy:.4f}")


import numpy as np

def find_redundant(X, names, threshold=0.9):
    constant = [
        names[i] for i in range(X.shape[1])
        if np.std(X[:, i]) == 0
    ]

    valid = [i for i in range(X.shape[1]) if i not in [
        names.index(n) for n in constant
    ]]

    corr = np.corrcoef(X[:, valid], rowvar=False)
    active = [names[i] for i in valid]
    dropped = []

    while True:
        pairs = []
        for i in range(len(active)):
            for j in range(i + 1, len(active)):
                r = corr[i, j]
                if abs(r) > threshold:
                    pairs.append((active[i], active[j], r))

        if not pairs:
            break

        counts = {n: 0 for n in active}
        for a, b, r in pairs:
            counts[a] += 1
            counts[b] += 1

        remove = max(counts, key=counts.get)
        dropped.append(remove)

        keep = [i for i, n in enumerate(active) if n != remove]
        corr = corr[np.ix_(keep, keep)]
        active = [active[i] for i in keep]

    return dropped, constant, active


rng = np.random.default_rng(1)
a = rng.normal(0, 1, 300)
c = rng.normal(0, 1, 300)

T = np.column_stack([
    a, a + rng.normal(0, 0.1, 300),
    c, -c + rng.normal(0, 0.1, 300),
    np.full(300, 5.0)
])

names = ["a", "b", "c", "d", "const"]

dropped, constant, remaining = find_redundant(T, names)

print("Dropped:", dropped)
print("Constant:", constant)
print("Remaining:", remaining)

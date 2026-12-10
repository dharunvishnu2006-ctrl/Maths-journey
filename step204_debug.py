
def strong_pairs(X, names, threshold=0.9):
    pairs = []
    p = X.shape[1]

    for i in range(p):
        for j in range(i+1, p):
            r = np.cov(X[:, i], X[:, j], bias=True)[0, 1] / (
                np.std(X[:, i]) * np.std(X[:, j])
            )

            if abs(r) > threshold:
                pairs.append((names[i], names[j], round(r, 3)))

    return pairs

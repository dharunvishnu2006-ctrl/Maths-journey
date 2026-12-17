import numpy as np

def entropy(p):
    p = np.array(p, dtype=float)
    p = p[p > 0]
    return -np.sum(p * np.log2(p))

def information_gain(labels, feature):
    labels = np.array(labels)
    feature = np.array(feature)

    parent_entropy = entropy([
        np.mean(labels == 1),
        np.mean(labels == 0)
    ])

    weighted_entropy = 0

    for value in [0, 1]:
        group = labels[feature == value]

        if len(group) == 0:
            continue

        probabilities = [
            np.mean(group == 1),
            np.mean(group == 0)
        ]

        weighted_entropy += (
            len(group) / len(labels)
        ) * entropy(probabilities)

    return parent_entropy - weighted_entropy


labels = [1,1,1,1,1,0,0,0,0,0,0,0]
night_shift = [1,1,1,1,0,1,0,0,0,0,0,0]
heavy_load = [1,1,1,0,0,1,1,1,0,0,0,0]
new_agent = [1,0,1,0,1,0,1,0,1,0,1,0]

print("Night:", information_gain(labels, night_shift))
print("Heavy:", information_gain(labels, heavy_load))
print("New agent:", information_gain(labels, new_agent))

print(information_gain(labels, [0]*12))
print(information_gain(labels, [1]*12))
print(information_gain(labels, labels))
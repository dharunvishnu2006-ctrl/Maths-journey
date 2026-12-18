import numpy as np

# Calculate mutual information
def mutual_information(joint):
    joint = np.array(joint, dtype=float)

    px = np.sum(joint, axis=1)
    py = np.sum(joint, axis=0)

    total = 0

    for i in range(joint.shape[0]):
        for j in range(joint.shape[1]):
            if joint[i, j] > 0:
                total += joint[i, j] * np.log2(
                    joint[i, j] / (px[i] * py[j])
                )

    return total


# Test 1: Independent variables
print(mutual_information([[0.25, 0.25],
                          [0.25, 0.25]]))

# Test 2: Zero cells
print(mutual_information([[0.5, 0],
                          [0, 0.5]]))

# Test 3: Constant variable
print(mutual_information([[0.5, 0.5],
                          [0, 0]]))

# Test 4: Main example
joint = [[0.4, 0.1],
         [0.1, 0.4]]

print(mutual_information(joint))
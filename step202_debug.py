import numpy as np

def is_fraud(history, new_amount):
    mu = np.mean(history)
    sigma = np.std(history)

    z = (new_amount - mu) / sigma
    return abs(z) > 3

history = [500, 520, 480, 510, 490, 505, 495]

print(is_fraud(history, 50000))
print(is_fraud(history, 5))
print(is_fraud(history, 515))
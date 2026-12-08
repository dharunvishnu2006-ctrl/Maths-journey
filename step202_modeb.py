import numpy as np
from scipy.stats import norm

schools = {
    "A": {"Arun": 92, "Bala": 88, "Chitra": 90, "Divya": 86},
    "B": {"Elan": 75, "Farah": 50, "Gopi": 55, "Hari": 60},
    "C": {"Indu": 70, "Jaya": 70, "Kavin": 70},
}


def fair_rank(schools):
    results = []

    for school, students in schools.items():
        marks = np.array(list(students.values()))

        mu = np.mean(marks)
        sigma = np.std(marks)

        for name, mark in students.items():

            # Handle identical marks
            if sigma == 0:
                z = 0
            else:
                z = (mark - mu) / sigma

            percentage = norm.cdf(z) * 100

            results.append(
                (name, school, mark, z, percentage)
            )

    results.sort(key=lambda item: item[3], reverse=True)

    return results


rankings = fair_rank(schools)

for name, school, mark, z, percentage in rankings:
    print(
        name, school, mark,
        round(z, 2),
        round(percentage, 2)
    )

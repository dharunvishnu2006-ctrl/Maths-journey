from scipy.stats import uniform, norm

# Part 1: Milk van
van = uniform(loc=5, scale=20)
print(van.cdf(15) - van.cdf(10))

# Part 2: Exam marks
exam = norm(loc=60, scale=10)

p = exam.cdf(75)
print(p)

mark = exam.ppf(0.90)
print(mark)

check = exam.cdf(mark)
print(check)

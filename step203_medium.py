
import numpy as np

rng = np.random.default_rng(42)
n = 10000

rain = rng.random(n) < 0.3
umbrellas = np.where(rain, rng.poisson(20, n), rng.poisson(5, n))
ice_creams = np.where(rain, rng.poisson(5, n), rng.poisson(30, n))

total = umbrellas + ice_creams

print("E[U]:", umbrellas.mean())
print("E[I]:", ice_creams.mean())
print("E[U + I]:", total.mean())

print("Var[U]:", umbrellas.var())
print("Var[I]:", ice_creams.var())
print("Var[U] + Var[I]:", umbrellas.var() + ice_creams.var())
print("Var[U + I]:", total.var())

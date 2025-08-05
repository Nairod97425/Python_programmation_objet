import sympy as sp
from math import sqrt

# Trouver les solutions de 3x² -7x = 23

x = sp.symbols('x')
equation = 3*x**2 - 7*x - 23
solutions = sp.solve(equation, x)

# Correction

a, b, c = 3, -7, -23
Delta = b ** 2 - 4 * a * c
x1 , x2 = (-b + sqrt( Delta )) / (2 * a), \
(-b - sqrt (Delta )) / (2 * a)
print (x1 , x2)
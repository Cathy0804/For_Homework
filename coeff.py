import sympy as sp
import numpy as np

# define symbols
E, F, G, l, m, n = sp.symbols('E F G l m n')

# define coefficients
# solutions of a, b, c, d
a = -l/E - (l * F**2 - m * E * F)/(E * (G * E - F**2)) 
b = (l * F - m * E)/(G * E - F**2)
c = -m/E - (m * F**2 - n * E * F)/(E * (G * E - F**2)) 
d = (m * F - n * E)/(G * E - F**2) 
# coefficients in the first expanded expression (of the 'third fundamental form')
l_1 = (a**2) * E + 2 * a * b * F + (b**2) * G
l_2 = 2 * (a * c * E + (a * d + b * c) * F + b * d * G)
l_3 = (c**2) * E + 2 * c * d * F + (d**2) * G
# coefficients in the second expanded expression
r_1 = ((l**2) * G - 2 * m * l * F + (m**2) * E)/(E * G - F**2)
r_2 = (2 * m * l * G + 2 * n * m * E - 2 * (m**2) * F - 2 * n * l * F)/(E * G - F**2)
r_3 = ((n**2) * E - 2 * n * m * F + (m**2) * G)/(E * G - F**2)
# forming pairs of coefficients respectively 
LHS = [l_1, l_2, l_3]
RHS = [r_1, r_2, r_3]

# verify
result = []
# Using one expression of coefficient minus the other expression. If the two expressions are equal then the result must be zero.
# Three coefficients are verified in one go, producing a list of results (which should be a list of zeros).
for i in range(3):
    d = sp.simplify(LHS[i] - RHS[i]) 
    result.append(d)
print(result)

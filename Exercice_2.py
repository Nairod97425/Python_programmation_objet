from math import gcd

# Sachant qu’il existe dans la librairie math une fonction gcd(a,b) qui renvoie le plus grand diviseur commun à a et b, trouvez la forme irréductible de la somme : 217 / 440 + 101 / 256 + 86 / 71

a = 217 / 440
b = 101 / 256
c = 86  / 71

division = gcd(int(a + b + c))

print("Le plus grand commun diviseur de", a, b, c, "est", division)

# Corection 

d = 440 * 256 * 71
n = 217 * 256 * 71 + 101 * 440 * 71 + 86 * 440 * 256
pgcd = gcd (d, n)
print ( n // pgcd , d // pgcd )
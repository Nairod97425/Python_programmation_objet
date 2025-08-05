# Affichez les 40 premiers nombres de la suite de Fibonacci définie par la récurrence Φ0 = Φ1 = 1 et Φn+2 = Φn+1 + Φn.

# Initialisation des deux premiers nombres de Fibonacci
fib_sequence = [1, 1]

# Génération des 38 nombres suivants
for i in range(2, 40):
    next_fib = fib_sequence[-1] + fib_sequence[-2]
    fib_sequence.append(next_fib)

# Affichage de la suite
for index, value in enumerate(fib_sequence):
    print(f"F_{index} = {value}")

# Correction

p0 , p1 = 1, 1
for i in range (40):
    print (p0 )
    p0, p1 = p1, p1 + p0



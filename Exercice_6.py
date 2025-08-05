# Affichez les nombres compris entre 1 à 100 et divisibles par 3, 5 ou 7.
for i in range(1,101):
    if i % 3 == 0 or i % 5 == 0 or i % 7 == 0:
        print(i)

# Correction

# Alternativement , sans utiliser or:
for i in range(1, 101):
    if i % 3 == 0:
        print (i)
    elif i % 5 == 0:
        print (i)
    elif i % 7 == 0:
        print (i)
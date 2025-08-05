# Afficher les nombres pairs inférieurs à 40.
for i in range(40):
    if i % 2 == 0:
        print(i)

# Correction  

for i in range(1, 20):
    print(2 * i)

# Solution alternative

for i in range(2, 40, 2):
    print(i)


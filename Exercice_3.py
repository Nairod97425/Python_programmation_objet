# Modifiez l’indentation du code de l’exemple précédent de façon à ce qu’il affiche toutes les valeurs de factorial(x) pour x de 1 à 10 et non pas uniquement factorial(10).

f = 1
for i in range(1, 11):
    f = f * i
    print(f)
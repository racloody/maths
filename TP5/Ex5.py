x = 0
limit = 7500
while x**2 < limit:
    x+=1

print(f"Le plus grand entier au carré inferieur à {limit} est {x-1}.")

'''Vérification'''
from math import sqrt #On importe le module de racine carré de la librairie math.
print(f"[Vérification] La racine carré de {limit} est {(sqrt(limit))} et {x-1}²={(x-1)**2}.")
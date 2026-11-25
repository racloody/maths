print("Debut de la méthode")
debut = int(input("Entrez un nombre entier début : "))
fin = int(input("Entrez un nombre entier fin : "))
x=debut
y=x**2
cal=""
for i in range (debut, fin):
    cal += f"{x}² + "
    print(f"La somme plus le carré de {x} est égale à {y}")
    x +=1
    y+=x**2
cal += f"{x}² = "
    
print(f"La somme totale de {cal}{y}")
  
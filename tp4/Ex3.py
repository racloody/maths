print("Début de la méthode table")
n=int(input("Entrez un nombre entier n : "))
debut = int(input("Entrez un nombre entier début : "))
fin = int(input("Entrez un nombre entier fin : "))
for i in range (debut,fin+1):
    m=i*n
    print(f"{i} x {n} = {m}")
print("Fin de la méthode table")
"""Plusieurs exercices de maths à executer"""
def main():
    
    #Dit à l'utilisateur si l'entier donné est pair ou impair
    def pair_impair():
        n=int(input("Entrez un nombre entier : "))
        if n%2 == 0:
            return("C'est pair ")
        else :
            return("C'est impair ")

    #Dit à l'utilisateur si l'entier donné est positif ou négatif
    def positif_negatif():
        n=int(input("Entrez un nombre entier : "))
        if n>0:
            return("C'est positif")
        elif n==0:
            return("C'est Nul !")
        else:
            return("negatif")

    #Donne le prix du forfait en fonction de la quantité de données choisi
    def stockage():
        qte = int(input("Choisir une quantité de données : "))
        prix = 0.0
        if qte <= 50:
            prix = 1.30
            return (f"le prix est égal à {prix} €")
        elif qte >50 and qte<=200:
            prix = 4.0
            return (f"le prix est égal à {prix} €")
        elif qte > 200 and qte <= 2000:
            prix = 13.0
            return (f"le prix est égal à {prix} €")
        else:
            return ("L'abonnement avec la quantité désirée n'est pas disponible !")
 
    #Trie deux nombres entiers dans l'ordre croissant
    def tri2n():
        print("Début de la méthode tri2n")
        a = int(input("Veuillez entrer un nombre entier a : "))
        b = int(input("Veuillez entrer un nombre entier b : "))
        if a>b:
            return (f"{b} <= {a}")
        elif a<b:
            return (f"{a} <= {b}")
        elif a==b:
            return (f"{a} = {b}")
        print("Fin de la méthode tri2n")

    #Trie trois nombres entiers dans l'ordre croissant
    def tri3n():
        print("Début de la méthode tri3n")
        a = int(input("Veuillez entrer un nombre entier a : "))
        b = int(input("Veuillez entrer un nombre entier b : "))
        c = int(input("Veuillez entrer un nombre entier c : "))
        if b>a and c>b:
            return (f"{a} <= {b} <= {c}")
        elif c>a and b>c:
            return (f"{a} <= {c} <= {b}")
        elif a>b and c>a:
            return (f"{b} <= {a} <= {c}")
        elif c>b and a>c:
            return (f"{b} <= {c} <= {a}")
        elif a>c and b>a:
            return (f"{c} <= {a} <= {b}")
        elif b>c and a>b:
            return (f"{c} <= {b} <= {a}")

        print("Fin de la méthode tri3n")


    print("Faire ctrl + c pour arrêter le programme.")
    choixfx = int(input("Choisir un programme. 1 pour pair/impair, 2 pour positif/negatif, 3 pour stockage, 4 pour le tri2n, 5 pour le tri3n : "))
    if choixfx == 1:
        return(pair_impair())
    elif choixfx == 2:
        print(positif_negatif())
    elif choixfx == 3:
        print(stockage())
    elif choixfx == 4:
        print(tri2n())
    elif choixfx == 5:
        print(tri3n())
    else:
        return ("Aucune fonction sélectionnée !")

while True:
    print(main())
y = 2018 #Initialisation de la variable y pour les années
sub = 50000 #Initialisation de la variable sub pour les abonnés
while sub < 300000: #Tant que le nombre d'abonnés est inférieur à 300 000, on incrémente l'année et on multiplie sub par 1.3
    y+=1
    sub*=1.3
print(f"En {y}, vous aurez {int(sub)} abonnés !")





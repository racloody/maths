'''Guess The Number'''
import random as rd
from random import randint

number =rd.randint(100,999)
str_number=str(number)
n1,n2,n3=str_number[0],str_number[1],str_number[2]

print (str_number)
guess = input("Entrez un nombre entier de 3 chiffres.")
g1,g2,g3=guess[0],guess[1],guess[2]
rep=""
if g1 == n1 and g2 == n2 and g3 == n3:
    print ("Bravo")
else:
    if g1 == n1:
        rep="Le premier chiffre est bon, "
    else:
        rep="Le premier chiffre est faux, "
    if g2 == n2:
        rep+="le second est bon"
        
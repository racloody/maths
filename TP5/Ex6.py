import random as rd #aliassage de random par rd
from random import randint
'''Initialisation des variables pts qui est le total de points et tours qui compte les tours'''

pts = 0
tours = 0
while pts<10 and tours<100:
    d1 = rd.randint(1,6)
    d2 = rd.randint(1,6) 
    tours+=1
    if d1+d2 == 7:
        pts+=5
    else:
        pts-=1

print(f"Score = {pts} pour {tours} tours !")


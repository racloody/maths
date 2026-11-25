x = int(input("Entrez un entier naturel : "))
l = []
y=x
rest =x

for i in range (x+1):
    while y != 0 :
        print(x,l,y,rest)
        rest=x%y
        if rest == 0:
            l.append(y)
        y-=1

print(f"voici les beaux diviseurs {l}")

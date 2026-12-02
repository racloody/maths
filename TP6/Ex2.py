inpt=int(input("Entrez un entier : "))
def nb_diviseurs (n):
    nbdiv=0
    for i in range (1,n+1):
        if n%i==0:
            nbdiv +=1
    return(nbdiv)



def list_div(n):
    l_div=[]
    for i in range(1,n+1):
        if n%i==0:
            l_div.append(i)
    return l_div

# print(list_div(inpt))

def est_premier(n):
    l_div=[] 
    for i in range (1, n+1):
        if n%i==0:
            l_div.append(i)
    if len(l_div) == 2:
        return True
    else:
        return False

# print(est_premier(inpt))

def sum_div(n):
    count = 0
    l_div = list_div(n)
    for i in range(len(l_div)):
        count += l_div[i]
    return count
        
print(sum_div(inpt))
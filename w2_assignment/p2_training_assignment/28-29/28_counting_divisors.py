import math
def divisors_of(z):
    res=1
    for i in range(2,int(math.sqrt(z))+1):
        m=0
        while(z%i==0):
            m+=1
            z//=i
        if(m>0): 
            res*=(m+1)
    if(z>1): 
        res*=2
    return res
n=int(input())
print(divisors_of(n))
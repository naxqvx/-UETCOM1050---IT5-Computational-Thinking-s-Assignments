import math
def is_quadratic(z):
    temp=int(math.sqrt(z))
    if(temp**2==z):
        return True
    else:
        return False
k=int(input())
for i in range(int(1e6+11)):
    if(is_quadratic(i)):
        print(i,end=" ")
        k-=1
    if(k==0):
        break
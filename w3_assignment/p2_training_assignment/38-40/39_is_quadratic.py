import math
def is_quadratic(z):
    temp=int(math.sqrt(z))
    if(temp**2==z):
        return True
    else:
        return False
n=int(input())
if(is_quadratic(n)):
    print("Yes")
else:
    print("No")
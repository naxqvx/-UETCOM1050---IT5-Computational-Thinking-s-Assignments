import math
def is_quadratic(z):
    temp=int(math.sqrt(z))
    if(temp**2==z):
        return True
    else:
        return False
a=[int(v) for v in input().split()]
ans=temp=0
for i in a:
    if i>=0 and is_quadratic(i):
        ans+=i
        temp+=1
if(temp==0):
    print("-")
else:
    ans/=temp
    print(f"{ans:.1f}")
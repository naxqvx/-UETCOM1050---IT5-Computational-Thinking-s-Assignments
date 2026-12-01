import math
def peri(x,y,z):
    cv=x+y+z
    return cv
def area(x,y,z):
    p=peri(x,y,z)/2
    s=math.sqrt(p*(p-x)*(p-y)*(p-z))
    return s
a,b,c=map(int,input().split())
print(f"{peri(a,b,c):.1f} {area(a,b,c):.3f}")

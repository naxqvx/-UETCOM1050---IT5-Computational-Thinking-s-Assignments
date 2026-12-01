import math
def areTriangleEdges(x,y,z):
    return (x+y>z) and (x+z>y) and (y+z>x)
a,b,c=map(int,input().split())
if areTriangleEdges(a,b,c):
    print("Day la 3 canh cua mot tam giac")
    cv=a+b+c
    p=cv/2
    s=math.sqrt(p*(p-a)*(p-b)*(p-c))
    print(f"{cv:.2f} {s:.1f}")
else:
    print("Day khong phai la 3 canh cua mot tam giac")
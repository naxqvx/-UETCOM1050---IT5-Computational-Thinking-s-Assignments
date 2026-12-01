def GCD(x,y):
    while y!=0:
        x,y=y,x%y
    return x
a,b=map(int,input().split())
print(f"{a//GCD(a,b)}/{b//GCD(a,b)}")
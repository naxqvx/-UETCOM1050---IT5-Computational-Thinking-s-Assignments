def sum(x,y):
    return x+y
def quotient(x,y):
    return x/y
a,b,c=map(int,input().split())
ans1=sum(sum(a,b),c)
ans2=sum(quotient(a,b),c)
ans3=quotient(a,sum(b,c))
print(f"{ans1} {ans2:.2f} {ans3:.3f}")
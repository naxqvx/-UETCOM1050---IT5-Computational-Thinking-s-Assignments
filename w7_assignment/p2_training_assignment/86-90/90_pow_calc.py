def pow(x,n):
    return x**n
k,x=map(int,input().split())
ans=0
for i in range(k):
    ak,nk=map(int,input().split())
    ans+=ak*pow(x,nk)
print(ans)
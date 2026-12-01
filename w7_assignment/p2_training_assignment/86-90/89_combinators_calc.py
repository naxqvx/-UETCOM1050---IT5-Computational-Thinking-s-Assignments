def fact(n):
    if(n<=1):
        return 1
    return n*fact(n-1)
m=int(input())
ans=0
for i in range (m):
    n,k=map(int,input().split())
    ans+=fact(n)//(fact(k)*fact(n-k))
print(ans)
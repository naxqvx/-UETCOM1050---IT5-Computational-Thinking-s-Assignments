n=int(input())
a=[int(v) for v in input().split()]
ans=max(a)
for i in range(n):
    if(a[i]==ans):
        print(ans,i)
        break
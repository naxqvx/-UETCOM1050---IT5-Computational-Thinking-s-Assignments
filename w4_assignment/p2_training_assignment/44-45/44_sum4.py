n=int(input())
a=[int(v) for v in input().split()]
ans=0
for i in range(n):
    if(i%2==0):
        ans+=a[i]
print(ans)
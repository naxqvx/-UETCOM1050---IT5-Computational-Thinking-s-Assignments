n=int(input())
a=[int(v) for v in input().split()]
ans=0
for i in a:
    if(i%2==0):
        ans+=1
print(ans)
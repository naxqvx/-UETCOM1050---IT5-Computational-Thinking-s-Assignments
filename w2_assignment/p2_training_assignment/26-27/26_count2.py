n=int(input())
ans=0
for i in range(1,n+1):
    if(i%15==0):
        ans+=i
print(ans)
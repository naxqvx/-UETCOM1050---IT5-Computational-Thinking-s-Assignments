m,n=map(int,input().split())
ans=0
for i in range(m,n+1):
    if(i%3==0):
        ans+=1
print(ans)
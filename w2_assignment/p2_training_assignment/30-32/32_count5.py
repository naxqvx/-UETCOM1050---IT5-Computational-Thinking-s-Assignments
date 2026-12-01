m,n=map(int,input().split())
ans1=ans2=0
for i in range(m,n+1):
    if(i%3==0 or i%5==0):
        ans1+=1
    if(i%2==0):
        ans2+=i
print(ans1,ans2)
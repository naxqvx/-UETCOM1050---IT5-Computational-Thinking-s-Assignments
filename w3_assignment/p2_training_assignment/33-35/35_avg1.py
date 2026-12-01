import math
m,n=map(int,input().split())
a=[0]*(n+9)
a[0]=a[1]=1
ans=temp=0
for i in range(2,int(math.sqrt(n))+1):
    if a[i]==0:
        for j in range(i*i,n+1,i):
            a[j]=1
for i in range(m,n+1):
    if(a[i]==0):
        ans+=i
        temp+=1
ans/=temp
print(f"{ans:.2f}")   
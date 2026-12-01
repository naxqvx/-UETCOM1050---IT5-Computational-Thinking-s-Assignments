import math
n=int(input())
a=[0]*(n+9)
a[0]=a[1]=1
for i in range(2,int(math.sqrt(n))+1):
    if a[i]==0:
        for j in range(i*i,n+1,i):
            a[j]=1
print("Yes" if a[n]==0 else "No")
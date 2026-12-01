from math import sqrt
sieve=[0]*int(1e6+8)
sieve[0]=1
sieve[1]=1
for i in range(2,int(sqrt(int(1e6+4)))+1):
    if sieve[i]==0:
        for j in range(i*i,int(1e6+4)+1,i):
            sieve[j]=1
n=int(input())
while n<=0:
    n=int(input())
print("Yes" if sieve[n]==0 else "No")
import math
a=[0]*int(1e6+9)
a[0]=a[1]=1
for i in range(2,int(math.sqrt(int(1e6)+3))+1):
    if a[i]==0:
        for j in range(i*i,int(1e6)+3,i):
            a[j]=1
k=int(input())
for i in range(2,int(1e6)+3):
    if(a[i]==0):
        print(i,end=" ")
        k-=1
    if(k==0): 
        break
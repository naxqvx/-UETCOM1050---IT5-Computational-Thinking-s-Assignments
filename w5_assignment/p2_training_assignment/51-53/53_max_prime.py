import math
a=[0]*int(1e6+9)
a[0]=a[1]=1
for i in range(2,int(math.sqrt(int(1e6))+4)):
    if a[i]==0:
        for j in range(i*i,int(1e6)+4,i):
            a[j]=1
l=[int(v) for v in input().split()]
ans=2
fl=-1
for i in l:
    if(a[i]==0 and i>0):
        ans=max(ans,i)
        fl=1
if(fl==-1):
    print("-")
else:
    print(ans)
n,x=map(int,input().split())
a=[int(v) for v in input().split()]
fl=-1
for i in range(n):
    if(a[i]==x):
        print("Yes")
        print(i)
        fl=1
        break
if(fl==-1):
    print("No")
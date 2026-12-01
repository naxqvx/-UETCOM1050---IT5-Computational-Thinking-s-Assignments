n=int(input())
a=[int(v) for v in input().split()]
ans=0
fl=-1
for i in a:
    if(i%5==0):
        print(i,end=" ")
        ans+=i
        fl=1
if(fl==-1):
    print("-")
else:
    print()
    print(ans)
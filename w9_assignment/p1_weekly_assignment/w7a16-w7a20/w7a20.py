def count(num):
    ans=0
    while num!=0:
        ans+=1
        num//=10
    return ans
l=[int(v) for v in input().split()]
k=int(input())
res=0
for i in l:
    if count(i)==k:
        res+=i
print(res)
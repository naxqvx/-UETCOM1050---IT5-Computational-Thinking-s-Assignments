l=[int(v) for v in input().split()]
k=int(input())
res=[]
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]+l[j]==k:
            pair=[l[i]]
            pair.append(l[j])
            res.append(tuple(pair))
print(sorted(res))

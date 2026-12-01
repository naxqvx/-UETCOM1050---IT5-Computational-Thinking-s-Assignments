l=[int(v) for v in input().split()]
k=int(input())
res=[]
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]+l[j]==k:
            temp=[l[i]]
            temp.append(l[j])
            res.append(tuple(temp))
print(sorted(res))
l=[int(v) for v in input().split()]
freq={}
for i in l:
    freq[i]=freq.get(i,0)+1
res=[int(k) for k in freq]
print(res)
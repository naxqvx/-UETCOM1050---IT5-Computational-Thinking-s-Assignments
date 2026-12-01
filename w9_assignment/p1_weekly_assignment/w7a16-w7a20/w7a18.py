vec=[int(v) for v in input().split()]
odd=[]
even=[]
for v in vec:
    if v%2==0:
        even.append(v)
    else:
        odd.append(v)
even.sort()
odd.sort(reverse=True)
print(*(even+odd))
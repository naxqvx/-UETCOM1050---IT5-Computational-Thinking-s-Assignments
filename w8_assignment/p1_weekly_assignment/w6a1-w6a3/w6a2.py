l=[int(v) for v in input().split()]
s=[0]*len(l)
s[0]=l[0]
for i in range(1,len(l)):
    s[i]=s[i-1]+l[i]
print(s)
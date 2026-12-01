n=int(input())
a=[int(v) for v in input().split()]
pos=[]
neg=[]
for i in a:
    if(i>0):
        pos.append(i)
    elif(i<0):
        neg.append(i)
print(len(pos), len(neg))
print(*pos)
print(*neg)
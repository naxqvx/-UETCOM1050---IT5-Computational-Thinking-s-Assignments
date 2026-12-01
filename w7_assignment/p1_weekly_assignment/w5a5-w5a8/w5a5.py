def first_appearance(num,a):
    for i in range(len(a)):
        if a[i]==num:
            return i
    return -1
l=[int(v) for v in input().split()]
k=int(input())
print(first_appearance(k,l))
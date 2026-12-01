def merge(list1,list2):
    res=[]
    i=j=0
    while i<len(list1) and j<len(list2):
        if list1[i]<list2[j]:
            res.append(list1[i])
            i+=1
        else:
            res.append(list2[j])
            j+=1
    for index in range(i,len(list1)):
        res.append(list1[index])
    for index in range(j,len(list2)):
        res.append(list2[index])
    return res
l1=[int(v) for v in input().split()]
l2=[int(v) for v in input().split()]
print(merge(l1,l2))
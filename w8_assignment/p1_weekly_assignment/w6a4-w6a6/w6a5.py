dict={}
dict['positives']=dict['negatives']=dict['zeros']=0
l=[int(v) for v in input().split()]
for i in l:
    if i>0:
        dict['positives']+=1
    elif i<0:
        dict['negatives']+=1
    else:
        dict['zeros']+=1
print(dict)
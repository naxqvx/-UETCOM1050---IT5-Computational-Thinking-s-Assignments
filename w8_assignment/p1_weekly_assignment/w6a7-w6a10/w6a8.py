l=[str(s) for s in input().split()]
dict={}
for string in l:
    dict[string]=dict.get(string,0)+1
print(dict)
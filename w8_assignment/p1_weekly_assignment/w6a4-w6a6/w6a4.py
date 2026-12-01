dict={}
line=map(str,input().split())
for pair in line:
    splitter=pair.find(":")
    key=pair[:splitter]
    value=pair[splitter+1:]
    if key not in dict:
        value_list_of_key=[]
        dict[key]=value_list_of_key
    dict[key].append(value)
print(dict)
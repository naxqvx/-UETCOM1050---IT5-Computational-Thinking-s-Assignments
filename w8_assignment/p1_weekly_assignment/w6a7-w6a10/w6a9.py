def standardizing(str):
    str=str.replace("{","")
    str=str.replace("}","")
    str=str.replace("'","")
    str=str.replace("'","")
    return str
def inp(d):
    line=input()
    line=standardizing(line)
    splitter=line.find(":")
    key=line[:splitter]
    value=line[splitter+1:]
    d[key]=value
    return d
res={}
dict1={}
dict2={}
dict1=inp(dict1)
dict2=inp(dict2)
for key,value in dict1.items():
    res[key]=int(value)
    if key in dict2:
        res[key]+=int(dict2[key])
for key,value in dict2.items():
    if key not in res:
        res[key]=value
print(dict(sorted(res.items())))

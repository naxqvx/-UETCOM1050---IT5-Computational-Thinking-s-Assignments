#boyer-moore algo
vec=[int(v) for v in input().split()]
candicate=-1
votes=0
for v in vec:
    if(votes==0):
        candicate=v
        votes=1
    else:
        if(candicate==v):
            votes+=1
        else:
            votes-=1
votes=0
for v in vec:
    if candicate==v:
        votes+=1
if votes>len(vec)//2:
    print(candicate)
else:
    print("")
a=[int(v) for v in input().split()]
freq={}
for i in a:
    freq[i]=freq.get(i,0)+1
if(len(freq)<=1):
    print("-")
else:
    temp=2
    for i in sorted(freq,reverse=True):
        temp-=1
        if(temp==0):
            print(i)
            break
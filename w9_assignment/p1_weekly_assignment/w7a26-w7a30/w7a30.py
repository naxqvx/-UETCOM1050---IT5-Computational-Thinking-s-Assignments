with open("test.inp") as f:
    query=f.read().strip().split("\n")
result=[]
for q in query:
    lst=list(map(int,q.split()))
    best_len=1
    for i in range(1,len(lst)):
        curr_len=1
        for j in range(i):
            if lst[j]<lst[i]:
                curr_len+=1
        best_len=max(best_len,curr_len)
    result.append(best_len)
with open("test.out","w") as f:
    f.write("\n".join(map(str,result))+"\n")
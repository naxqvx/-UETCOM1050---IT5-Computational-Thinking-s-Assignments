vec=[int(v) for v in input().split()]
if len(vec)==0:
    print(0)
else:
    best_len,best_start=0,-1
    cur_start=-1
    for i in range(len(vec)-1):
        if vec[i]<=vec[i+1]:
            cur_start=i
        cur_len=i-cur_start+1
        if cur_len>best_len:
            best_len,best_start=cur_len,cur_start
    print(*vec[best_start:best_start+best_len])
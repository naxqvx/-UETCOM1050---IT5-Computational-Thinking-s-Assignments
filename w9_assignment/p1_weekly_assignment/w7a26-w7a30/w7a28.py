sieve=[True]*int(1e6+8)
def gen_sieve():
    sieve[0]=sieve[1]=False
    for i in range(2,int(int(1e6+4)**0.5)+1):
        if sieve[i]==True:
            for j in range(i*i,int(1e6+4),i):
                sieve[j]=False
N=int(input())
gen_sieve()
if N<=3:
    print(0)
else:
    best_len,best_start=0,-1
    cur_start=-1
    for i in range(2,N+1):
        if sieve[i]==False:
            if cur_start==-1:
                cur_start=i
            cur_len=i-cur_start+1
            if cur_len>best_len:
                best_len,best_start=cur_len,cur_start
        else:
            cur_start=-1
    if best_len==0:
        print(0)
    else:
        print(*range(best_start,best_start+best_len))
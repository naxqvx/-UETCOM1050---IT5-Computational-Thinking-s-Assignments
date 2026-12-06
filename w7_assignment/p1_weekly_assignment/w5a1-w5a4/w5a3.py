sieve=[0]*int(1e6+9)
def gen_sieve():
    sieve[0]=sieve[1]=1
    for i in range(2,int(int(1e6+5)**0.5)+1):
        if sieve[i]==0:
            for j in range(i*i,int(1e6+5)+1,i):
                sieve[j]=1
def is_prime(num):
    if num<0:
        return False
    return True if sieve[num]==0 else False
n=int(input())
gen_sieve()
print(is_prime(n))

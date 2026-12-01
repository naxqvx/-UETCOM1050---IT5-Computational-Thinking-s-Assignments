from math import sqrt
def factorizing(N):
    result={}
    for i in range(2,int(sqrt(N))+1):
        while N%i==0:
            result[i]=result.get(i,0)+1
            N//=i
    if N>1:
        result[N]=result.get(N,0)+1
    return result
def counting_divisors(factors):
    res=1
    for exp in factors.values():
        res*=(exp+1)
    return res
def counting_odd_divisors(factors):
    res=1
    for base,exp in factors.items():
        if base!=2:
            res*=(exp+1)
    return res
def counting_even_divisors(factors):
    return counting_divisors(factors)-counting_odd_divisors(factors)
n=int(input())
print(counting_even_divisors(factorizing(n)))
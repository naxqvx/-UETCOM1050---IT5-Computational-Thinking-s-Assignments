from math import sqrt
def largest_prime_factor_of(n):
    res=0
    for i in range(2,int(sqrt(n))+1):
        while n%i==0:
            n//=i
            res=max(res,i)
    if n>1:
        res=max(res,n)
    return res
n=int(input())
print(largest_prime_factor_of(n))
def factorizing(num):
    result={}
    for base in range(2, int(num**0.5)+1):
        while num%base==0:
            result[base]=result.get(base,0)+1
            num//=base
    if num>1:
        result[num]=result.get(num,0)+1
    return result
def divisors_sum(result):
    res=1
    for base,exp in result.items():
        res*=(base**(exp+1)-1)//(base-1)
    return res
def is_perfect(num):
    return divisors_sum(factorizing(num))-num==num
n=int(input())
print(is_perfect(n))
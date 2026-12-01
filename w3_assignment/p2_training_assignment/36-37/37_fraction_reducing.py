import math
def fraction_reduce(top,bot):
    if(bot<0):
        top,bot=-top,-bot
    gcd=math.gcd(top,bot)
    return top//gcd, bot//gcd
def process(frac):
    top,bot=frac
    if(bot==0):
        print("ERROR")
        return
    sign='-' if top<0 else ""
    top=abs(top)
    if(top==0):
        print(0)
    elif bot==1:
        print(f"{sign}{top}")
    else:
        print(f"{sign}{top}/{bot}")
m,n=map(int,input().split())
process(fraction_reduce(m,n))
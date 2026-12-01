from math import sqrt
def is_quadratic(num):
    temp=int(sqrt(num))
    return temp*temp==num
n=int(input())
fl=-1
for i in range(n+1):
    if is_quadratic(i):
        print(i,end=" ")
        fl=1
if fl==-1:
    print("No number")
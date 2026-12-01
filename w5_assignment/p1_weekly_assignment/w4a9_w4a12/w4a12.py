from math import pow
x,n=map(int,input().split())
r=0.7/100
print(int(x*pow((1+r),n)))
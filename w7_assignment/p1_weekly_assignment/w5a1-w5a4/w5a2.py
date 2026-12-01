def swap(num1,num2):
    num1,num2=num2,num1
    return (num1,num2)
a,b=map(int,input().split())
print(swap(a,b))
def are_negative(num1,num2):
    return num1<0 and num2<0
a=int(input())
b=int(input())
if are_negative(a,b):
    print("Yes")
else:
    print("No")
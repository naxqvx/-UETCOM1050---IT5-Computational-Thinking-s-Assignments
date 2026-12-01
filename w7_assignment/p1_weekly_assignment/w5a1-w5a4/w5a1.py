def Max_Of_Two(num1,num2):
    return num1 if num1>num2 else num2
a,b=map(int,input().split())
print(Max_Of_Two(a,b))
def calc(num1,num2,operator):
    if operator=="+":
        return num1+num2
    if operator=="-":
        return num1-num2
    if operator=="*":
        return num1*num2
    if operator=="/":
        return num1/num2
a,b,op=map(str,input().split())
num1=int(a)
num2=int(b)
print(f"{calc(num1,num2,op):.2f}")
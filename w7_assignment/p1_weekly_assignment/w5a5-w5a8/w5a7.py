def calc(num1,num2,operator):
    '''
    Hàm tính kết quả của 4 phép toán cơ bản.
    
    Các tham số:
        num1: Số thứ nhất
        num2: Số thứ hai
        operator: Phép toán, một trong bốn ký tự "+", "-", "*", "/"
        
    Giá trị trả về:
        Tổng: num1+num2 (operator là "+")
        Hiệu: num1-num2 (operator là "-")
        Tích: num1*num2 (operator là "*")
        Thương: num1/num2 (operator là "/")
        
    Ngoại lệ:
        ZeroDivisionError: operator="/" và num2=0.
        ValueError: operator không là một trong bốn phép toán trên.
    '''
    if operator=="+":
        return num1+num2
    if operator=="-":
        return num1-num2
    if operator=="*":
        return num1*num2
    if operator=="/":
        return num1/num2
a,b,op=map(str,input().split())
num1=float(a)
num2=float(b)
print(f"{calc(num1,num2,op):.2f}")

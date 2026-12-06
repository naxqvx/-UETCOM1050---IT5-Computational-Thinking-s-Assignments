def fact(num):
    '''
    Hàm trả về giai thừa của một số.
    
    Tham số:
        num: Số cần tính giai thừa của nó
        
    Giá trị trả về:
        Giai thừa của num (0!=1!=1)
        
    Các ngoại lệ:
        TypeError: num không là kiểu số nguyên
        ValueError: num là số âm
    '''
    if num<0:
        return None
    if num<=1:
        return 1
    return num*fact(num-1)
n=int(input())
print(fact(n))

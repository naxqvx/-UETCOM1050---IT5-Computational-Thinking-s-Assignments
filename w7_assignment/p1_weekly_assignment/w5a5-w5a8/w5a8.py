def hamming_distance(num1,num2):
    '''
    Hàm tính khoảng cách Hamming giữa hai số nguyên không âm.
    
    Các tham số:
        num1: Số nguyên không âm thứ nhất
        num2: Số nguyên không âm thứ hai

    Giá trị trả về:
        Số vị trí bit mà hai số có giá trị khác nhau, tức số lượng bit 1 trong kết quả phép XOR num1 ^ num2.
        
    Các ngoại lệ:
        TypeError: num1 hoặc num2 không phải số nguyên
        ValueError: num1 hoặc num2 là số âm.
    '''
    return bin(num1^num2).count('1')
x,y=map(int,input().split())
print(hamming_distance(x,y))

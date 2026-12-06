def first_appearance(lst,num):
    '''
    Hàm tìm vị trí xuất hiện đầu tiên của một số trong danh sách đã cho.
    
    Các tham số:
        lst: Danh sách đã cho
        num: Số cần tìm
        
    Các giá trị trả về:
        i: Vị trí xuất hiện đầu tiên của số cần tìm trong danh sách đã cho
        -1: Số cần tìm không ở trong danh sách đã cho
    '''
    for i in range(len(lst)):
        if lst[i]==num:
            return i
    return -1
l=[int(v) for v in input().split()]
k=int(input())
print(first_appearance(l,k))

def is_num(digit):
    return '0'<=digit<='9'
def splitting(str):
    result=[]
    for c in str:
        temp=""
        if is_num(c):
            temp+=c
        else:
            result.append(int(temp))
            temp=""
    return result
def avg(lst):
    return sum(lst)/len(lst)
paragraph=input()
numbers=splitting(paragraph)
print(sum(numbers),avg(numbers))
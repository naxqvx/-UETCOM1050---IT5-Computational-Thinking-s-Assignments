def is_divisible_by_5(z):
    if(z%5==0):
        return True
    else:
        return False
n=int(input())
print("Yes" if is_divisible_by_5(n) else "No")
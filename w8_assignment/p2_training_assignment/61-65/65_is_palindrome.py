def is_palindrome(z):
    if(s!=s[::-1]):
        return False
    return True
s=input()
print("Yes" if is_palindrome(s) else "No")
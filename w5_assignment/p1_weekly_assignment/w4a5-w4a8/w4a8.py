def is_palindrome(s):
    return s==s[::-1]
n=int(input())
cnt=0
while not is_palindrome(str(n)):
    n+=int(str(n)[::-1])
    cnt+=1
print(cnt)
print(n)

x=int(input())
temp=0
while x!=0:
    temp+=x%10
    x//=10
temp%=10
print(temp)
if(temp==9):
    print("may man")
else:
    print("chua may man")
a,b,c=map(int,input().split())
if (a==b) and (a==c) and (b==c):
    print("=")
else:
    if(a>b and a>c):
        print(a)
    if(b>a and b>c):
        print(b)
    if(c>a and c>b):
        print(c)
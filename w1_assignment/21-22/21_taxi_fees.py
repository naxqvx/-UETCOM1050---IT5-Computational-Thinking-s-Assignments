n=int(input())
if(n==1):
    print(12000)
else:
    if(n<=30):
        print(12000+10000*(n-1))
    else:
        print(12000+10000*29+9000*(n-30))

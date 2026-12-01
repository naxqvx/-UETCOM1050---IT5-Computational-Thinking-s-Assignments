month,year=map(int,input().split())
if (year%400==0 or (year%4==0 and year%100!=0)) and month==2:
    print(29)
else:
    if(month%2!=0 or month==8):
        print(31)
    else:
        print(30)
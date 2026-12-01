def is_valid(day,month):
    if not(1<=month<=12):
        return False
    if month==2:
        return 1<=day<=29
    days_31_month=[1, 3, 5, 7, 8, 10, 12]
    if month in days_31_month:
        return 1<=day<=31
    return 1<=day<=30
n,t=map(int,input().split())
if is_valid(n,t):
    day_of_year=0
    for m in range(1,t):
        if m==2:
            day_of_year+=29
        elif m in [1, 3, 5, 7, 8, 10, 12]:
            day_of_year+=31
        else:
            day_of_year+=30
    print(day_of_year+n)
else:
    print(is_valid(n,t))

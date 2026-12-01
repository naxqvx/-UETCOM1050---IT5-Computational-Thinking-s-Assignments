def is_beautiful(nums):
    freq={}
    for v in nums:
        freq[v]=freq.get(v,0)+1
    for key,value in freq.items():
        if key!=value:
            return False
    return True
lst=[int(v) for v in input().split()]
if is_beautiful(lst):
    print("Yes")
else:
    freq={}
    for v in lst:
        freq[v]=freq.get(v,0)+1
    y=0
    for key,value in freq.items():
        if key>value:
            for i in range(value-key):
                lst.remove(key)
                y+=1
        elif key<value:
            for i in range(value):
                lst.remove(key)
                y+=1
    print(y)
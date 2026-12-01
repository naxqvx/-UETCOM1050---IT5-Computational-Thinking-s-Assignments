def max_sub_num(num,length):
    best=s[:length]
    for i in range(len(s)-k+1):
        temp=s[i:i+k]
        best=max(best,temp)
    return best
s=input()
k=int(input())
print(max_sub_num(s,k))
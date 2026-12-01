def collatz_sequences_length_of(num):
    ans=0
    while num!=1:
        if num%2==0:
            num//=2
            ans+=1
        else:
            num=num*3+1
            ans+=1
    return ans
n=int(input())
temp=0
map={}
for i in range(1,n+1):
    map.update({i:collatz_sequences_length_of(i)})
    temp=max(temp,collatz_sequences_length_of(i))
for k,v in map.items():
    if v==temp:
        print(k,v)
        break
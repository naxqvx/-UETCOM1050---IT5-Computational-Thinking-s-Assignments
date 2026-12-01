str=input().split()
freq={}
for word in str:
    freq[word]=freq.get(word,0)+1
for i in range(len(str)-1,-1,-1):
    if freq[str[i]]!=1:
        freq[str[i]]-=1
        str.pop(i)
print(str)
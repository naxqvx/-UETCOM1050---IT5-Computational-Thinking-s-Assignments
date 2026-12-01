s=input()
freq={}
ans=-1
s=s.replace(" ","")
s=s.lower()
for i in s:
    freq[i]=freq.get(i,0)+1
    ans=max(ans,freq[i])
for k in freq:
    if(freq[k]==ans):
        print(f"{k}:{freq[k]}")
        break
s1=input()
s2=input()
ans=0
while(s1.find(s2)!=-1):
    ans+=1
    s1=s1.replace(s2,'',1)
print(ans)
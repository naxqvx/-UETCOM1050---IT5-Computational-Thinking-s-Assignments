s=input()
ans=""
fl=1
for i in range(len(s)):
    if(s[i].isalpha() and fl==1):
        ans+=s[i].upper()
        fl=-1
    elif (s[i]==' '):
        fl=1
        ans+=s[i]
    else:
        ans+=s[i]
print(ans)
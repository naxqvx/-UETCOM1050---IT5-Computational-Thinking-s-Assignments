a=[int(v) for v in input().split()]
ans=0
for i in a:
    if i<0 and (ans==0 or i>ans):
        ans=i
print(ans if ans!=0 else "-")
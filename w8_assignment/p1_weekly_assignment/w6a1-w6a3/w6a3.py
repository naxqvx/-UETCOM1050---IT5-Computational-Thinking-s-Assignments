tup=tuple(map(int,input().split()))
k=int(input())
k%=len(tup)
print(tup[k:]+tup[:k])
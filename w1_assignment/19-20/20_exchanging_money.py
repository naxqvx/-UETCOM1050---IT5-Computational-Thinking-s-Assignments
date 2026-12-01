n=int(input())
nam_k=hai_k=mot_k=0
while(n>=5000):
    nam_k+=1
    n-=5000
while(n>=2000):
    hai_k+=1
    n-=2000
while (n>=1000):
    mot_k+=1
    n-=1000
print(nam_k, hai_k, mot_k)
TBHKI,TBHKII=map(float,input().split())
TBCN=(TBHKI+TBHKII*2)/3
print(f"{TBCN:.1f}")
if TBCN>=8:
    print("Gioi")
elif TBCN>=6.5:
    print("Kha")
elif TBCN>=5.0:
    print("Trung binh")
elif TBCN>=3.5:
    print("Yeu")
else:
    print("Kem")
def hamming_distance(num1,num2):
    return bin(num1^num2).count('1')
x,y=map(int,input().split())
print(hamming_distance(x,y))
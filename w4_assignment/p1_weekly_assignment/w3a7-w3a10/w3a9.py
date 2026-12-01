def are_triangle_edges(edge1,edge2,edge3):
    return edge1+edge2>edge3 and edge1+edge3>edge2 and edge2+edge3>edge1
a=int(input())
b=int(input())
c=int(input())
if are_triangle_edges(a,b,c):
    print("Yes")
else:
    print("No")
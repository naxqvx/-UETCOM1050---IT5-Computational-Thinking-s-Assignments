def draw_rect(w,h):
    for row in range(h):
        if row==0 or row==h-1:
            print('*'*w)
        else:
            print('*'+' '*(w-2)+'*')
d,r=map(int,input().split())
draw_rect(d,r)

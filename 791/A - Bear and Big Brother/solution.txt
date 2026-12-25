m,j=map(int,input().split())
if m>j:
    print(0)
else:
    i=0
    while m <= j:
       
        m=m*3
        j=j*2
        i=i+1
    print(i)
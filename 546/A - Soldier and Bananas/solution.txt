k,n,w=map(int,input().split())
p=k*((w*(w+1))/2)
if p<=n:
    print(0)
else:
    print(int(p-n)) 
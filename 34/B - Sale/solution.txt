n,m=map(int,input().split())
price=list(map(int,input().split()))
price.sort()
s=0
for i in range(m):
    if price[i]< 0:
        s+=(price[i])*(-1)
    else:
        break
print(s)
n=int(input())
for i in range(n):
    m=int(input())
    s=sorted(list(map(int,input().split())))
    a=min(s[z]-s[z-1] for z in range(1,m))
    print(a)
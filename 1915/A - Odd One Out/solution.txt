n=int(input())
for _ in range(n):
    a,b,c=map(int,input().split())
    if a==b and b!=c:
        print(c)
    elif a==c and c!=b:
        print(b)
    elif b==c and c!=a:
        print(a)
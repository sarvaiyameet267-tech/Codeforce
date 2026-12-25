n=int(input())
for _ in range(n):
    a,b=map(int,input().split())
    x=max(2*min(a,b),max(a,b))
    print(x*x)
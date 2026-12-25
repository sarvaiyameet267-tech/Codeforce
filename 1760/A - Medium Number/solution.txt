n=int(input())
for _ in range(n):
    a,b,c=list(map(int,input().split()))
    m=sorted([a,b,c])
    print(m[1])
    
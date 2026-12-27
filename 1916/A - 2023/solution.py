n=int(input())
for i in range(n):
    n,k=map(int,input().split())
    l=list(map(int,input().split()))
    p=1
    for x in l:
        p*=x
    if 2023%p==0:
        print("YES")
        ans=[2023//p] + [1]*(k-1)
        print(*ans)
    else:
        print("NO")
    
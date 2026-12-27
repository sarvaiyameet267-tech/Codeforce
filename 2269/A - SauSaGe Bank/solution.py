n=int(input())
for _ in range(n):
    m,j=map(int,input().split())
    print(2**(m-(j-1))+2*(j-1))
n=int(input())
for i in range(n):
    num=list(map(int,input().split()))
    num.sort()
    x=num[1]-num[0]
    print(x)
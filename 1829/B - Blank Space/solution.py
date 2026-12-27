n=int(input())
for _ in range(n):
    m=int(input())
    j=list(map(int,input().split()))
    c=0
    maxstreak=0
    for num in j:
        if num==0:
            c+=1
            if c>maxstreak:
                maxstreak=c
        else:
            c=0
    print(maxstreak)
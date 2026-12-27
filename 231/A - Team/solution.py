n=int(input())
team=0
for i in range(n):
    x=list(map(int,input().split()))
    if sum(x)>=2:
        team+=1
print(team)
    
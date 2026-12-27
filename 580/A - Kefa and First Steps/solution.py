n=int(input())
s=list(map(int,input().split()))
max=1
c=1
for i in range(1,n):
    if s[i]>=s[i-1]:
        c+=1
    else:
        if c>max:
            max=c
        c=1
if c>max:
    max=c
print(max)
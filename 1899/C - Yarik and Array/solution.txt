n=int(input())
for i in range(n):
    x=int(input())
    l1=list(map(int,input().split()))
    maxsum=l1[0]
    currentsum=l1[0]
    for j in range(1,x):
        if l1[j]%2==l1[j-1]%2:
            currentsum=l1[j]
            maxsum=max(maxsum,currentsum)
        else:
            currentsum=max(l1[j],currentsum+l1[j])
            maxsum=max(currentsum,maxsum)
    print(maxsum)
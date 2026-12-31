for i in range(int(input())):
    x,y=map(int,input().split())
    l1=list(map(int,input().split()))
    l2=list(map(int,input().split()))
    maxexp=0
    p=0
    m=0
    for i in range(0,min(x,y)):
        rem=y-(i+1)
        p+=l1[i]
        if l2[i]>m:
            m=l2[i]
        exp=p+(m*rem)
        if exp>maxexp:
            maxexp=exp
    print(maxexp)
        
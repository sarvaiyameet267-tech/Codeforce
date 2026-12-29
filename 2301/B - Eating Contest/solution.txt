n=int(input())
for i in range(n):
    x,y=map(int,input().split())
    a,b=map(int,input().split())
    if a==x or a==1 or b==y or b==1 or (x*y)%2==0:
        print("Alice")
    else:
        print("Bob")
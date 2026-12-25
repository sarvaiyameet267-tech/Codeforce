import math
n=int(input())
for i in range(n):
    x,y,z=map(int,input().split())
    g=math.gcd(x,y)
    if (x//g)<=z and (y//g)<=z:
        print(1)
    else:
        print(2)
n = int(input())
x = 0
 
while n > 0:
    if n >= 100:
        x += n // 100
        n = n % 100
    elif n >= 20:
        x += n // 20
        n = n % 20
    elif n >= 10:
        x += n // 10
        n = n % 10
    elif n >= 5:
        x += n // 5
        n = n % 5
    else:
        x += n
        n = 0
 
print(x)
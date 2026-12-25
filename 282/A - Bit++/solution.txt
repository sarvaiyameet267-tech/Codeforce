import sys
 
lines = sys.stdin.read().splitlines()
n = int(lines[0].strip())
x = 0
 
for i in range(1, n + 1):
    op = lines[i].strip()
    if op in ("++X", "X++"):
        x += 1
    elif op in ("--X", "X--"):
        x -= 1
 
print(x)
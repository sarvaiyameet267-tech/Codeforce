import sys
 
n = int(sys.stdin.readline().strip())
 
if n % 2 == 0:
    sys.stdout.write(str((n // 2)))
else:
    sys.stdout.write(str(-((n// 2)+1)))
import sys
 
m, n = map(int, sys.stdin.readline().split())
sys.stdout.write(str(m * n // 2))
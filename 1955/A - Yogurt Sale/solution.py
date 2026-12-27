t = int(input())
for _ in range(t):
    n, a, b = map(int, input().split())
    print(min(2 * a, b) * (n // 2) + a * (n % 2))
a, b, s = map(int, input().split())
min_steps = abs(a) + abs(b)
    
if s >= min_steps and (s - min_steps) % 2 == 0:
        print("Yes")
else:
        print("No")
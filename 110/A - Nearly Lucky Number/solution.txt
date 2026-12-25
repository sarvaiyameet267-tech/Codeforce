n = input()
l = sum(digit in "47" for digit in n)
 
print("YES" if l in (4, 7) else "NO")
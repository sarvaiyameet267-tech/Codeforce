s = input()
 
# ── Write your solution here ──
numbers = sorted([int(num) for num in s.split("+")])
x="+".join(map(str,numbers))
print(x)
import sys
 
lines = sys.stdin.read().split('
')
 
guest = lines[0].strip()
 
host = lines[1].strip()
 
pile = lines[2].strip()
combined=guest+host
# ── Write your solution here ──
 
if sorted(combined)==sorted(pile):
    print("YES")
else:
    print("NO")
       
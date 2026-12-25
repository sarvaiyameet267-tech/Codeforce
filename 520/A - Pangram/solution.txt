import sys
 
tokens = sys.stdin.read().split()
x=len(set(tokens[1].lower()))
if x==26:
        print("YES")
else:
        print("NO")
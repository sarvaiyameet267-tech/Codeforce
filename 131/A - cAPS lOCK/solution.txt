n=input()
if (n[1:].isupper() or len(n) == 1 or n[1:].isupper()):
    print(n.swapcase())
else:
    print(n)
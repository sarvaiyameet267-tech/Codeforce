t = int(input())
 
for _ in range(t):
    s = input()
    c0 = s.count('0')
    c1 = s.count('1')
 
    ans = 0
    for i in range(len(s)):
        if s[i] == '0':
            if c1 > 0:
                c1 -= 1
            else:
                ans = len(s) - i
                break
        else:
            if c0 > 0:
                c0 -= 1
            else:
                ans = len(s) - i
                break
 
    print(ans)
n=input()
j=0
target="hello"
for ch in n :
    if ch==target[j]:
        j+=1
    if j==5:
        break
print("YES" if j==5 else "NO")
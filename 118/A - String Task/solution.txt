n=list(input())
x=["a","e","i","o","u","y"]
y=[]
for i in range(len(n)):
    if n[i].lower() not in  x:
        y.append("."+n[i].lower())
print("".join(y))
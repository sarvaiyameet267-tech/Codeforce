for _ in range(int(input())):
    n=input()
    chars=list(n)
    lower=[]
    upper=[]
    for i in range(len(n)):
        if chars[i]=="b":
            chars[i]=""
            if lower:
                idx=lower.pop()
                chars[idx]=""
        elif chars[i]=="B":
            chars[i]=""
            if upper:
                idx=upper.pop()
                chars[idx]=""
        elif chars[i].islower():
            lower.append(i)
        else:
            upper.append(i)
    print("".join(chars))
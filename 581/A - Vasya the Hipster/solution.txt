a, b = map(int, input().split())
same=min(a,b)
diff=(max(a,b)-same)//2
 
 
print(same, diff)
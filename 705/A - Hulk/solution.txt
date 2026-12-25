n = int(input())
for i in range(n):
    word = "love" if i % 2 else "hate"
    ending = "it" if i == n - 1 else "that"
    print(f"I {word} {ending}", end=" ")
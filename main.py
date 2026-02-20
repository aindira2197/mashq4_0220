# 1
text = input()
print(text.upper())

# 2
text = input()
print(text.lower())

# 3
text = input()
print(text.title())

# 4
text = input()
new = ""
for c in text:
    if c.isalpha():
        new += c
print(new)

# 5
text = input()
print(text.replace("a", "@"))

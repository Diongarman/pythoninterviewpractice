text = "hello world"
d = {}
for char in text:
    d[char] = d.get(char, 0) + 1

print(d) 

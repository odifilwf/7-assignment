s = input().split()
d = {}

for w in s:
    if w not in d:
        d[w] = 1
    elif w in d:
        d[w] += 1
print(d)
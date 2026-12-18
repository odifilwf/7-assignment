s = input()
d = {}

for ch in s:
    if ch not in d:
        d[ch] = 1
    elif ch in d:
        d[ch] += 1
print(d)
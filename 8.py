s = input().split()
d = {}
for ch in s:
    l = len(ch)
    if l in d:
        d[l].append(ch)
    else:
        d[l] = [ch]
print(d)
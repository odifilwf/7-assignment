s = input().split()
d = {}
for ch in s:
    a = ch[0]
    if a in d:
        d[a].append(ch)
    else:
        d[a] = [ch]
print(d)
d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'c': 4}
d = {}

for ch in d1:
    d[ch] = d1[ch]
for ch in d2:
    if d2[ch] not in d:
        d[ch] = d2[ch]
    elif d2[ch] in d and d1[ch] > d2[ch]:
        d[ch] = d1[ch]
    elif d2[ch] in d and d1[ch] < d2[ch]:
        d[ch] = d2[ch]
print(d)


d = {'a': 1, 'b': 2, 'c': 3}
inverted = {}

for ch in d:
    value = d[ch]
    inverted[value] = ch

print(inverted)
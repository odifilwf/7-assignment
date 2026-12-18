n = int(input())
d = {}
for i in range(n):
    parts = input().split()
    key = parts[0]
    if len(parts) == 1:
        val = ""
    elif parts[1].upper() == "NONE":
        val = None
    else:
        val = parts[1]
    d[key] = val

print(d)
cleaned = {k: v for k, v in d.items() if v is not None and v != ""}
print(cleaned)
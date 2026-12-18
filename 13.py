d = {}
while True:
    s = input().strip()
    if not s:
        break
    name, score = s.split()
    d[name] = int(score)

print(d)
for name, score in d.items():
    status = "Pass" if score >= 60 else "Fail"
    print(f"{name}: {status}")
s = input().lower()
counts = {"vowels": 0, "consonants": 0}
for ch in s:
    if ch.isalpha():
        if ch in "aeiou":
            counts["vowels"] += 1
        else:
            counts["consonants"] += 1
print(counts)
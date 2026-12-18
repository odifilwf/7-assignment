s = input()
d = {}
m_f = 0
m_l = ''
for ch in s:
    if ch not in d:
        d[ch] = 1
    elif ch in d:
        d[ch] += 1
for ch in d:
    if d[ch] > m_f:
        m_f = d[ch]
        m_l = ch
print(m_l)
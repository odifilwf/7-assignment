n = int(input())
d = {}
for i in range(n):
    sub, res = input().split()
    d[sub] = int(res)
m_s = ""
m_r = 0
for sb in d:
    if d[sb] > m_r:
        m_s = sb
        m_r = d[sb]
print(m_s)
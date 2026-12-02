pat = 'roygbv'
cur = 0
prg = input()
d = 0

for c in prg:
    cur += 1
    d += 1
    while pat[cur % len(pat)] != c:
        cur += 1
        d += 1

print (d)

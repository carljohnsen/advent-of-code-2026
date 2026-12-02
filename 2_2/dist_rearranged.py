pat = 'roygbv'
prg = input()
d = 0

cnts = dict()
for p in pat:
    cnts[p] = 0

for c in prg:
    cnts[c] += 1

last = 6
for c in 'rvbgyo':
    if cnts[c] > 0:
        d += last
        if cnts[c] > 1:
            d += (cnts[c]-1) * len(pat)
        last = 5
    else:
        last -= 1

print (d)

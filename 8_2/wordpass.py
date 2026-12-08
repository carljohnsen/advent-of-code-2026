seed = input().split()[-1]
og_seed = seed[:]
start = int(input().split()[-1])-1
start += 100_000_000_000_000
length = int(input().split()[-1])

vlut = []
ilut = []
beg, end = 0, 1
runseed = seed
for i in range(5):
    ilut.append((len(runseed), len(runseed)+(end-beg)))
    newpart = runseed[beg:end][::-1]
    vlut.append(newpart[:2])
    beg += 1
    end = beg + beg + 1
    runseed += newpart

def layer_of_index_linear(i, ilut):
    for l in range(len(ilut)):
        b, e = ilut[l]
        if i >= b and i < e:
            return l

import math
def layer_of_index(i, _):
    return (math.isqrt(8 * (i-len(seed)) + 1) - 1) // 2

def reverse_lookup(i, l, ilut, vlut):
    while i > 4:
        j = i - ilut[l-1][-1]
        if j >= 2:
            steps = j // 2
            return vlut[l-steps][j - 2*steps]
        elif l < len(vlut):
            return vlut[l][j]
        i = 2*l - j
        l = layer_of_index(i, ilut)
    return seed[i]

i = ilut[-1][-1]
print (start, length)
l = len(ilut)
while i < start + length:
    i = ilut[-1][-1]
    ilut.append((i, i + len(ilut) + 1))
    a = reverse_lookup(i, l, ilut, vlut)
    b = reverse_lookup(i+1, l, ilut, vlut)
    vlut.append(a+b)
    l += 1

result = ''
l = layer_of_index(start, ilut)
for i in range(start, start+length):
    result += reverse_lookup(i, l, ilut, vlut)
    if i == ilut[l][-1]-1:
        l += 1

print (result)

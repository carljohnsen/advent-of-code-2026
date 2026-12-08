instructions = []
last = input()
while last != '':
    instructions.append(last)

    try:
        last = input()
    except EOFError:
        break

ats = dict()
betweens = dict()
froms = dict()
unknown = []
for i in instructions:
    toks = i.split()
    label = toks[0]
    #print (i)
    if toks[2] == 'at':
        ats[label] = list(map(int, toks[-1].split(',')))
    elif toks[2] == 'between':
        label_a = toks[-3]
        label_b = toks[-1]
        betweens[label] = label_a, label_b
    elif toks[-2] == 'from':
        offset = list(map(int, toks[2].split(',')))
        froms[label] = offset, toks[-1]
    else:
        unknown.append(i)

def halfway(a, b):
    x = b[0] - a[0]
    y = b[1] - a[1]
    rx = x // 2
    ry = y // 2
    return rx + a[0], ry + a[1]

def vadd(a, b):
    return a[0] + b[0], a[1] + b[1]

while len(betweens) > 0 or len(froms) > 0:
    found = False
    bks = list(betweens.keys())
    for bk in bks:
        if betweens[bk][0] in ats and betweens[bk][1] in ats:
            bet = betweens[bk]
            a = ats[bet[0]]
            b = ats[bet[1]]
            ats[bk] = halfway(a, b)
            del betweens[bk]
            found = True

    fks = list(froms.keys())
    for fk in fks:
        if froms[fk][-1] in ats:
            base = ats[froms[fk][-1]]
            offset = froms[fk][0]
            ats[fk] = vadd(base, offset)
            del froms[fk]
            found = True

    if not found:
        break

print (len(ats), len(betweens), len(froms))
print (ats['SHOVEL'])



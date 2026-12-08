instructions = []
last = input()
while last != '':
    instructions.append(last)

    try:
        last = input()
    except EOFError:
        break

def negvec(v):
    return (-v[0], -v[1])

def parse(instructions):
    ats = dict()
    betweens = dict()
    froms = dict()
    unknown = []
    for i in instructions:
        toks = i.split()
        label = toks[0]
        #if label in ats:
        #    if label in betweens:
        #        del betweens[label]
        #    if label in betweens:
        #        del froms[label]
        #    continue
        #print (i)
        if toks[2] == 'at':
            ats[label] = list(map(int, toks[-1].split(',')))
        elif toks[2] == 'between':
            label_a = toks[-3]
            label_b = toks[-1]
            if label not in betweens:
                betweens[label] = []
            betweens[label].append((label_a, label_b))
        elif toks[-2] == 'from':
            label2 = toks[-1]
            offset = list(map(int, toks[2].split(',')))
            if label not in froms:
                froms[label] = []
            froms[label].append((offset, label2))
            if label2 not in froms:
                froms[label2] = []
            froms[label2].append((negvec(offset), label))
        else:
            unknown.append(i)
    return ats, betweens, froms

ats, betweens, froms = parse(instructions)

def rewrite_instruction(i, dups):
    toks = i.split()
    found = False
    if toks[0] in dups:
        found = True
        toks[0] = dups[toks[0]]
    elif toks[2] == 'between':
        if toks[-3] in dups:
            found = True
            toks[-3] = dups[toks[-3]]
        if toks[-1] in dups:
            found = True
            toks[-1] = dups[toks[-1]]
    elif toks[-2] == 'from':
        if toks[-2] in dups:
            found = True
            toks[-2] = dups[toks[-2]]
    if found:
        print (i, ' '.join(toks))
    return ' '.join(toks)

def resolve_cycles(dups, cur, visited):
    if cur in dups:
        ns = dups[cur]
        #if all([n in visited for n in ns]):
        #    del dups[

def apply_dups(dups):
    for k,v in dups.items():
        if len(v) > 1:
            print (k, v)
    assert (all([len(d) == 1 for d in dups.values()]))
    dks = list(dups.keys())
    for dk in dks:
        dups[dk] = dups[dk].pop()
    for dk in dks:
        if dups[dk] in dups:
            del dups[dk]

    aks = list(ats.keys())
    for ak in aks:
        if ak in dups:
            v = ats[ak]
            del ats[ak]
            ak = dups[ak]
            ats[ak] = v

    fks = list(froms.keys())
    for fk in fks:
        frs = froms[fk]
        frs = [(p, dups[l]) if l in dups else (p, l) for (p, l) in frs]
        if fk in dups:
            del froms[fk]
            fk = dups[fk]
        froms[fk] = frs

    bks = list(betweens.keys())
    for bk in bks:
        bets = betweens[bk]
        newbets = []
        for bet in bets:
            a = dups[bet[0]] if bet[0] in dups else bet[0]
            b = dups[bet[1]] if bet[1] in dups else bet[1]
            newbets.append((a, b))
        if bk in dups:
            del betweens[bk]
            bk = dups[bk]
        betweens[bk] = newbets


# Remove duplicate labels
while True:
    found = False
    dups = dict()
    aks = list(ats.keys())
    for ak0 in aks:
        for ak1 in aks:
            if ak0 == ak1: continue
            if ats[ak0] == ats[ak1]:
                if ak0 not in dups:
                    dups[ak0] = set()
                dups[ak0].add(ak1)
                if ak1 not in dups:
                    dups[ak1] = set()
                dups[ak1].add(ak0)
                found = True
                apply_dups(dups)
            if found: break
        if found: break
    if found: continue
    if len(dups) > 0:
        apply_dups(dups)
        continue

    found = False
    dups = dict()
    fks = list(froms.keys())
    for fk0 in fks:
        for fk1 in fks:
            if fk0 == fk1: continue
            for v0 in froms[fk0]:
                for v1 in froms[fk1]:
                    if v0 == v1:
                        if fk0 not in dups:
                            dups[fk0] = set()
                        dups[fk0].add(fk1)
                        if fk1 not in dups:
                            dups[fk1] = set()
                        dups[fk1].add(fk0)
                        found = True
                        apply_dups(dups)
                    if found: break
                if found: break
            if found: break
        if found: break
    if found: continue
    if len(dups) > 0:
        apply_dups(dups)
        continue

    dups = dict()
    bks = list(betweens.keys())
    for bk0 in bks:
        for bk1 in bks:
            if bk0 == bk1: continue
            b0s = betweens[bk0]
            b1s = betweens[bk1]
            for b0 in b0s:
                for b1 in b1s:
                    if (b0[0] == b1[0] and b0[1] == b1[1]) or \
                            (b0[1] == b1[0] and b0[0] == b1[1]):
                        if bk0 not in dups:
                            dups[bk0] = set()
                        dups[bk0].add(bk1)
                        if bk1 not in dups:
                            dups[bk1] = set()
                        dups[bk1].add(bk0)
                        found = True
                        apply_dups(dups)
                    if found: break
                if found: break
            if found: break
        if found: break
    if found: continue
    if len(dups) > 0:
        apply_dups(dups)
        continue

    print ('done')
    break

def halfway(a, b):
    x = b[0] - a[0]
    y = b[1] - a[1]
    rx = x // 2
    ry = y // 2
    return rx + a[0], ry + a[1]

def vadd(a, b):
    return a[0] + b[0], a[1] + b[1]

def vsub(a, b):
    return a[0] - b[0], a[1] - b[1]

found = True
while found:
    found = False

    bks = list(betweens.keys())
    for bk in bks:
        bets = betweens[bk]
        if bk in ats:
            for i in reversed(range(len(bets))):
                bet = bets[i]
                if bet[0] in ats:
                    found = True
                    ats[bet[1]] = vadd(ats[bk], vsub(ats[bk], ats[bet[0]]))
                elif bet[1] in ats:
                    found = True
                    ats[bet[0]] = vadd(ats[bk], vsub(ats[bk], ats[bet[1]]))
                else:
                    continue
                del bets[i]
            if bets == []:
                del betweens[bk]
            continue

        for i in reversed(range(len(bets))):
            bet = bets[i]
            la = bet[0]
            lb = bet[1]
            if la in ats and lb in ats:
                a = ats[la]
                b = ats[lb]
                ats[bk] = halfway(a, b)
                del bets[i]
                found = True
        if bets == []:
            del betweens[bk]
        else:
            betweens[bk] = bets

    fks = list(froms.keys())
    for fk in fks:
        if fk not in froms:
            continue
        if fk in ats:
            found = True
            for fr in froms[fk]:
                offset = negvec(fr[0])
                target = fr[-1]
                ats[target] = vadd(ats[fk], offset)
            del froms[fk]
            continue
        frs = froms[fk]
        collapse = False
        pos = 0,0
        for fr in frs:
            offset = fr[0]
            target = fr[-1]
            if target in ats:
                found = True
                collapse = True
                base = ats[target]
                pos = vadd(base, offset)
                break

        if collapse:
            ats[fk] = pos
            del froms[fk]
            for fr in frs:
                offset = fr[0]
                negoffset = negvec(offset)
                target = fr[-1]
                targetpos = vadd(pos, negoffset)
                ats[target] = targetpos
                if target in froms:
                    del froms[target]
                #if target in betweens:
                #    bet = betweens[target]
                #    if fk in bet:
                #        other = bet[0] if bet[1] == fk else bet[1]
                #        ats[other] = vadd(targetpos, negoffset)

if 'X' in ats:
    print ('FOUND!!!', ats['X'])
    quit()

print ('froms', any([k in ats for k in froms.keys()]))
print ('betweens', any([k in ats for k in betweens.keys()]))
print ('betweens with neighbour', any([any([v[0] in ats or v[1] in ats for v \
        in vs]) for k, vs in betweens.items() if k in ats]))
for bk, vs in betweens.items():
    if bk in ats:
        for v in vs:
            if v[0] in ats:
                print (bk, v[0], 'derive', v[1])
            if v[1] in ats:
                print (bk, v[1], 'derive', v[0])
#quit()

candidates = {'X'}
it = 0
seen = set()
while len(candidates) > 0:
    new_candidates = set()
    seen.update(candidates)
    for c in candidates:
        if c in ats:
            print (it, c, 'at', ats[c], '-' * 20)

    for f, vs in froms.items():
        for v in vs:
            for c in candidates:
                if f == c:
                    if v[-1] not in seen:
                        new_candidates.add(v[-1])
                    print (it, c, 'from', f, v)
                if v[-1] == c:
                    if f not in seen:
                        new_candidates.add(f)
                    print (it, c, 'from', f, v)

    for b, vs in betweens.items():
        for v in vs:
            for c in candidates:
                if c in v:
                    if b not in seen:
                        new_candidates.add(b)
                    if v[0] not in seen:
                        new_candidates.add(v[0])
                    if v[1] not in seen:
                        new_candidates.add(v[1])
                    print (it, c, 'between', b, v)

    it += 1
    candidates = set();
    for c in new_candidates:
        candidates.add(c)
    print (candidates)

print (len(ats), len(betweens), len(froms))
#print (ats['SHOVEL'])
#print (ats['X'])


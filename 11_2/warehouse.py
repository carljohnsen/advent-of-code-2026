import sys
import datetime

def lt(a, b):
    return a < b

def gt(a, b):
    return a > b

instructions = []
last = input()
while True:
    if last != '':
        toks = last.split()
        cond = None
        if 'if' in last:
            v = int(toks[-1])
            cond = (toks[-2], v)
        fun = None
        if toks[2] == 'acc':
            v = int(toks[4])
            fun = ('+', v)
        else:
            v = int(toks[2])
            fun = ('-', v)

        instructions.append((fun, cond))

    try:
        last = input()
    except EOFError:
        break

def ex(fn, a):
    op, v = fn
    if op == '+':
        return a + v
    elif op == '-':
        return v - a

def excond(cond, a):
    return cond and ((cond[0] == '<' and lt(a, cond[1])) or \
                    (cond[0] == '>' and gt(a, cond[1])))

def invex(fn, a):
    op, v = fn
    if op == '+':
        return -(v - a)
    elif op == '-':
        return v + -a

def run(acc, program):
    for fn, cond in program:
        if cond:
            if excond(cond, acc):
                acc = ex(fn, acc)
        else:
            acc = ex(fn, acc)
    return acc

def add_to_ranges(v, rs):
    for i in range(len(rs)):
        start, end = rs[i]
        if start <= v < end:
            print ('que?')
            continue
        if v == start-1:
            rs[i] = [start-1, end]
            return
        if v == end:
            rs[i] = [start, end+1]
            return

    rs.append([v, v+1])

def merge_or_keep(a, b):
    a_start, a_end = a
    b_start, b_end = b
    if a_start <= b_end and b_start <= a_end:
        return [min(a_start, b_start), max(a_end, b_end)]
    return None

def add_range_to_ranges(r, rs):
    for i in range(len(rs)):
        merge = merge_or_keep(r, rs[i])
        if merge:
            rs[i] = merge
            return
    rs.append(r)

def fix_overlap(rs):
    updated = True
    while updated:
        updated = False
        for i in range(len(rs)):
            if updated: break
            for j in range(i+1,len(rs)):
                merge = merge_or_keep(rs[i], rs[j])
                if merge:
                    rs[i] = merge
                    del rs[j]
                    updated = True
                if updated: break

def shift_range(r, fn):
    res = [invex(fn, r[0]), invex(fn, r[1]-1)]
    res = sorted(res)
    return [res[0], res[1]+1]

ranges = [[2026, 2027]]

step = 0
for fn, cond in reversed(instructions):
    sys.stdout.write(f'\r{step}')
    step += 1

    #if step == 50: break
    #print ('\n')
    #print (fn, cond)
    #print (ranges)
    #print ([end - start for start, end in ranges])

    new_ranges = []

    tstart = datetime.datetime.now()
    for start, end in ranges:
        if not cond:
            new_ranges.append(shift_range([start, end], fn))
        else:
            new_range = shift_range([start, end], fn)
            if cond[0] == '<':
                if new_range[0] < cond[1]:
                    new_range[1] = min(new_range[1], cond[1])
                    add_range_to_ranges(new_range, new_ranges)

                if end > cond[1]:
                    st = max(start, cond[1])
                    if end - st > 0:
                        add_range_to_ranges([st, end], new_ranges)
            elif cond[0] == '>':
                if new_range[1] > cond[1] + 1:
                    new_range[0] = max(new_range[0], cond[1]+1)
                    add_range_to_ranges(new_range, new_ranges)

                if start <= cond[1]:
                    en = min(end, cond[1]+1)
                    if en - start > 0:
                        add_range_to_ranges([start, en], new_ranges)
    tend = datetime.datetime.now()
    tfind = tend - tstart

    tstart = datetime.datetime.now()
    fix_overlap(new_ranges)
    tend = datetime.datetime.now()
    tfix = tend - tstart

    print (' ', tfind, tfix)
    ranges = new_ranges

#print (candidates)
cnt = 0
for start, end in ranges:
    cnt += end - start

print (cnt)

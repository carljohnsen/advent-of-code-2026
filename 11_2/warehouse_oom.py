import sys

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

candidates = {2026}

step = 0
for fn, cond in reversed(instructions):
    step += 1
    if step == 50:
        break

    if not cond:
        candidates = { invex(fn, c) for c in candidates }
    if cond:
        cs = { invex(fn, c) for c in candidates }
        candidates = { c for c in cs if excond(cond, c) } \
            .union({ c for c in candidates if not excond(cond, c) })

#print (candidates)
print (len(candidates))

from functools import partial
import sys
sys.setrecursionlimit(10000)

def num(a, state):
    return state * 10 + a

def mulnum(a, state):
    return state * a

def divnum(a, state):
    return int(state / a)

def replnum(a, b, state):
    return int(''.join([str(b) if int(c) == a else c for c in str(state)]))

def octnum(state):
    return int(oct(state)[2:])

def bksp(state):
    return int(state / 10)

def parse(button):
    button = button[1:-1]
    if button[0] == '*':
        a = int(button[1:])
        return partial(mulnum, a)
    if button[0] == '/':
        a = int(button[1:])
        return partial(divnum, a)
    if '->' in button:
        toks = button.split('->')
        a = int(toks[0])
        b = int(toks[1])
        return partial(replnum, a, b)
    if button == 'oct':
        return octnum
    if button == 'bksp':
        return bksp
    a = int(button)
    return partial(num, a)

prog = [parse(token) for token in input().split()]

total = set([0])
def rec(state):
    for o in prog:
        res = o(state)
        if res in total:
            continue
        if res < 10000:
            total.add(res)
            rec(res)

rec(0)
print (sum(total))

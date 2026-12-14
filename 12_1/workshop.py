key = None
rec = []
mun = []

recs = dict()
muns = dict()
n = None
idx = 0

last = input()
while True:
    if last == '':
        if idx == 0 and key:
            idx = 1
        elif idx == 1:
            assert len(rec) == n
            recs[key] = rec
            rec = []
            idx = 2
        elif idx == 2:
            muns[key] = mun
            mun = []
            key = None
            idx = 0
    else:
        if idx == 0:
            key = last.split('"')[1]
            is_rec = True
        elif idx == 1:
            if n is None: n = len(last)
            rec.append(last)
        elif idx == 2:
            mun.append(last)

    try:
        last = input()
    except EOFError:
        break

dirs = ['l','r','u','d']
endmap = {
    (n//2, 0)    : 'l',
    (n//2, n-1)  : 'r',
    (0,    n//2) : 'u',
    (n-1,  n//2) : 'd'
     }
starts = [(v,k) for k,v in endmap.items()]
dirmap = {
    'l' : ( 0, -1),
    'r' : ( 0,  1),
    'u' : (-1,  0),
    'd' : ( 1,  0)
     }

def bounds(p):
    return 0 <= p[0] < n and 0 <= p[1] < n

def vadd(a, b):
    return a[0] + b[0], a[1] + b[1]

muncosts = dict()

def shortest_path(room, start, cur, visited):
    if len(visited) > 0 and cur in endmap.keys():
        if room not in muncosts:
            muncosts[room] = dict()
        if start not in muncosts[room]:
            muncosts[room][start] = dict()
        muncosts[room][start][endmap[cur]] = len(visited)+1
    else:
        newvisited = visited.union({cur}) # copy
        for d in dirs:
            newp = vadd(cur, dirmap[d])
            if bounds(newp) and newp not in newvisited:
                e = muns[room][newp[0]][newp[1]]
                if e == '.':
                    shortest_path(room, start, newp, newvisited)

def fill_muncosts():
    for room in muns.keys():
        for d, p in starts:
            shortest_path(room, d, p, set())
    print (muncosts)

fill_muncosts()

def recurse(room, depth):
    if depth == 0: return
    for room_r in room:
        for room_c in room_r:
            exp = recs[room_c]
            for exp_r in exp:
                for exp_c in exp_r:
                    print (exp_c)

print ('room_types', len(recs))

last_n = n**9
last_total = last_n**2

print ('first dim', n)
print ('last dim', last_n)
print ('total_size', last_total, ', gb', last_total / 1024**3)

def same_exits():
    idxs = None
    for v in muns.values():
        l = [r[0] for r in v].index('.')
        r = [r[-1] for r in v].index('.')
        u = v[0].index('.')
        d = v[-1].index('.')
        i = l, r, u, d

        if idxs is None:
            idxs = i
        else:
            assert i == idxs

    print (idxs)
    print ('all good')

same_exits()

# Your idea is to not try to solve the expanded problem (you can't), but
# instead partition into smaller problems.
# 1. For each mundane, solve shortest path from each entry to each entry. In
#    the final, each mundane is 19**2, so a worst case (19**2)*4 + 19**2
#    O(V+E) = 1805 per mundane. This is a total of 64980 steps.
# 2. From the shortest paths, build a dict of key,start,end, to quickly lookup
#    the cost of the paths of each mundane. For each mundane, this is
#    4+3+2+1 = 10 combinations. Could be computed in max 649k steps.
# 3. Then build a map of mundane_start,mundane_end,start,end to quickly lookup
#    The cost of starting in start of mundane_start traversing to end of
#    mundane_end. This should be easy to build from 2. This should give
#    4*(36+35+..) = 4*666 = 2664 steps. As they're computed from 2, it's only
#    adding numbers.
# 4. Produce the same kind of map as 3, but with costs from 3, recursively for
#    each layer. Since each layer doesn't explode, it's only 2664 per layer, so
#    2664*10 = 26640.
# 5. Once that's produced, the final answer is just querying the final map for
#    going from left to right in that one.
#
# All in all this is sound, with the shortest paths being the heaviest hit.
# However, it's computed only once, and worst case is < 1M steps, so it should
# be fast. Nothing should explode in memory. Also, the only recursion is the
# back recursion, but that's a flat traversal of 10.

# Read input
lights = dict()
last = input()
while last != '':
    toks = last.split('-')
    cur = int(toks[0])
    conns = set([int(t) for t in toks[1].split(',')])
    lights[cur] = conns

    try:
        last = input()
    except EOFError:
        break

# Ensure all entries have all of their connections
ks = list(lights.keys())
for k in ks:
    for k2 in lights[k]:
        if k2 not in lights:
            lights[k2] = set([k])
        else:
            lights[k2].add(k)

# Find all of the corners and edges
corners = set()
edges = set()
for k,v in lights.items():
    if len(v) == 2:
        corners.add(k)
    if len(v) == 3:
        edges.add(k)

# Find a path to one of the ends
def find_path(path, ends):
    res = []
    for v in lights[path[-1]]:
        if v in ends:
            return path + [v]
        if v not in edges:
            continue
        elif v not in path:
            ret = find_path(path + [v], ends)
            if ret == []:
                continue
            if res == []:
                res = ret
            if len(res) > len(ret):
                res = ret
    return res

# Build the first row
lc = list(corners)
row = find_path([lc[0]], [lc[1]])
if row == []:
    row = find_path([lc[0]], [lc[2]])
#row = list(reversed(row))
grid = [row]
remaining = { v for v in lights.keys() if v not in row }
rowlen = len(row)
lut = dict()
for i in range(rowlen):
    lut[row[i]] = (0, i)

# Build the remaining rows into the grid
while len(remaining) > 0:
    last_row = grid[-1]
    new_row = []
    new_row_idx = len(grid)
    for i in range(rowlen):
        vs = lights[last_row[i]]
        for v in vs:
            if v in remaining:
                new_row.append(v)
                remaining.remove(v)
                lut[v] = (new_row_idx, i)
                break
    grid.append(new_row)

def vsub(a, b):
    return a[0] - b[0], a[1] - b[1]

def vadd(a, b):
    return a[0] + b[0], a[1] + b[1]

def rot_ok(os, luts):
    return vsub(os[0], os[1]) == vsub(luts[0], luts[1]) and \
            vsub(os[1], os[2]) == vsub(luts[1], luts[2]) and \
            vsub(os[0], os[2]) == vsub(luts[0], luts[2])

def rot90(p):
    newp = vsub(p, c)
    rotted = -newp[1], newp[0]
    res = vadd(rotted, c)
    return res


# input1
#o1 = 11,20
#o2 = 10,22
#o3 = 12,20

# input_final
o1 = 47,30
o2 = 29,59
o3 = 56,35

# Find the center
c = len(grid) // 2, rowlen // 2

# Find the rotation that makes the relative offsets in the grid match the
# relative offsets of the specific coordinates
os = [o1, o2, o3]
luts = [lut[1], lut[2], lut[3]]
rots = -1
for i in range(4):
    ls = luts[:]
    for _ in range(i):
        ls = list(map(rot90, ls))

    if rot_ok(os, ls):
       rots = i
       break

# Find the shift from local 0-based grid to the specific coordinates grid
l = lut[1]
for _ in range(rots):
    l = rot90(l)
og = vsub(o1, l)

# Extract, rotate, and shift the result entry
final_p = lut[2026]
for _ in range(rots):
    final_p = rot90(final_p)
final_p = vadd(final_p, og)
print (final_p)

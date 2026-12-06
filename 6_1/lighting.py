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

ks = list(lights.keys())
for k in ks:
    for k2 in lights[k]:
        if k2 not in lights:
            lights[k2] = set([k])
        else:
            lights[k2].add(k)

def pop_edges(d):
    k_edges = set()
    k_center = set()
    for k,v in d.items():
        if len(v) == 2 or len(v) == 3:
            k_edges.add(k)
            k_center = k_center.union(v)
    k_center = k_edges ^ k_center
    for k in k_center:
        d[k] = set([v for v in d[k] if v not in k_edges])
    for k in k_edges:
        del d[k]
    return d

while len(lights) > 1:
    pop_edges(lights)

print(lights)

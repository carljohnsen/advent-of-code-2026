col = dict()
last = input()
while last != '':
    v = int(last.strip())
    if v not in col:
        col[v] = 0
    col[v] += 1
    try:
        last = input()
    except EOFError:
        break

scol = list(reversed(sorted(col.items(), key=lambda v: v[1])))

print (scol[0][0] * scol[1][0] * scol[2][0])

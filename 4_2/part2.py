inp = ''
while True:
    try:
        inp += input().strip()
    except EOFError:
        break

found = False
cand = ''
i = 0
while i < len(inp):
    cand += inp[i]
    cand2 = cand

    collision = False
    j = 0
    while j < len(inp):
        for k in range(min(len(cand2), len(inp)-j)):
            if inp[j+k] == '?':
                continue
            if cand2[k] == '?':
                cand2 = cand2[:k] + inp[j+k] + cand2[k+1:]
            elif inp[j+k] != cand2[k]:
                collision = True
        if collision:
            break
        j += len(cand2)
    if not collision:
        found = True
        print (len(cand2))
        break
    i += 1

if not found:
    print ('Not found!', inp)

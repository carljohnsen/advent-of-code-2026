
def validate_prog(barcode, prog):
    if '?' in prog:
        for i in range(len(prog)):
            if prog[i] == '?':
                nprog = prog
                for c in 'roygbv':
                    nprog = nprog[:i] + c + nprog[i+1:]
                    if validate_prog(barcode, nprog):
                        return True
        return False
    tmp = barcode
    while tmp:
        for i in range(min(len(tmp), len(prog))):
            if tmp[i] == '?' or prog[i] == '?':
                continue
            elif prog[i] != tmp[i]:
                return False
        tmp = tmp[len(prog):]
    return True

def candidates(s):
    res = set([s[:i] for i in range(1,len(s)+1)])
    if '?' in s:
        skip = s.lstrip('?')
        res.union([skip[:i] for i in range(1, len(skip)+1)])
    return sorted(list(res), key=len)


total_count = 0
while True:
    try:
        inp = input()
    except EOFError:
        break

    found = False
    #print (candidates(inp))
    for c in candidates(inp):
        if validate_prog(inp, c):
            total_count += len(c)
            found = True
            break
    if not found:
        print ('Not found!', inp)

print (total_count)

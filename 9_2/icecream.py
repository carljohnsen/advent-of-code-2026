import sys
sys.setrecursionlimit(20000)

og_board = []
last = input()
while last != '':
    og_board.append(list(last))

    try:
        last = input()
    except EOFError:
        break

n = len(og_board)
m = len(og_board[0])

def print_board(b):
    for r in b:
        print(r)
    print()

#print_board(og_board)

board = [row[:] for row in og_board]
board[0][0] = 'F'
board[0][-1] = '7'
board[-1][0] = 'L'
board[-1][-1] = 'J'

# Adjecent
horleft = 'F-L'
horright = '7-J'
vertop = 'F|7'
verbot = 'L|J'

# left right up down
conmap = [[[['.', '.'] for _ in range(2)] for _ in range(2)] for _ in range(2)]
conmap[1][1][0][0] = '-'
conmap[1][0][1][0] = 'J'
conmap[1][0][0][1] = '7'
conmap[0][1][1][0] = 'L'
conmap[0][1][0][1] = 'F'
conmap[0][0][1][1] = '|'

converged = False
while not converged:
    converged = True
    for i in range(n):
        for j in range(m):
            e = board[i][j]
            if e == '.':
                left = '#' if j == 0 else board[i][j-1]
                right = '#' if j == m-1 else board[i][j+1]
                up = '#' if i == 0 else board[i-1][j]
                down = '#' if i == n-1 else board[i+1][j]

                l = left in horleft
                r = right in horright
                u = up in vertop
                d = down in verbot

                #print (i, j, e, left, right, up, down, l, r, u, d)

                # Two adjacent connections
                if sum([l,r,u,d]) == 2:
                    replacement = conmap[l][r][u][d]
                    #print (i, j, e, l, r, u, d, replacement)
                    if replacement != '.':
                        board[i][j] = replacement
                        converged = False
                        continue

                l = left == '.' or l
                r = right == '.' or r
                u = up == '.' or u
                d = down == '.' or d

                if sum([l,r,u,d]) == 2:
                    replacement = conmap[l][r][u][d]
                    #print (i, j, e, l, r, u, d, replacement)
                    if replacement != '.':
                        board[i][j] = replacement
                        converged = False
                        continue

#print_board(board)

start = None
steps = 0
for i in range(n):
    for j in range(m):
        if board[i][j] == '.':
            steps += 1
            if not start:
                start = i,j

if not start:
    start = 0,0

print (start, steps)

conmap2 = {
        'l': { 'J' : 'd', '-': 'l', '7': 'u' },
        'r': { 'L' : 'd', '-': 'r', 'F': 'u' },
        'u': { 'J' : 'r', '|': 'u', 'L': 'l' },
        'd': { 'F' : 'l', '|': 'd', '7': 'r' }
        }

conmap3 = { 'l': (0,1), 'r': (0,-1), 'u': (1,0), 'd': (-1,0) }

def vadd(a, b):
    return a[0] + b[0], a[1] + b[1]

def step(pos, last, cur_step):
    i, j = pos
    e = board[i][j]

    left = '#' if j == 0 else board[i][j-1]
    right = '#' if j == m-1 else board[i][j+1]
    up = '#' if i == 0 else board[i-1][j]
    down = '#' if i == n-1 else board[i+1][j]

    l = left in horleft
    r = right in horright
    u = up in vertop
    d = down in verbot

    #print (pos, e, last)
    if e != '.':
        if pos == start:
            return cur_step == steps
        else:
            if e in conmap2[last]:
                newlast = conmap2[last][e]
                #print (conmap3[newlast], newlast)
                return step(vadd(pos, conmap3[newlast]), newlast, cur_step)
            else:
                return False

    # Two adjacent connections
    cons = sum([l,r,u,d])
    if cons == 2:
        replacement = conmap[l][r][u][d]
        #print (i, j, e, l, r, u, d, replacement)
        if replacement != '.':
            board[i][j] = replacement
            newlast = conmap2[last][replacement]
            if step(vadd(pos, conmap3[newlast]), newlast, cur_step + 1):
                return True
            board[i][j] = '.'
            return False
        else:
            return False
    if cons > 2:
        return False

    if last == 'l':
        if down == '.':
            board[i][j] = '7'
            if step((i+1,j), 'u', cur_step + 1):
                return True
            board[i][j] = '.'
        if right == '.':
            board[i][j] = '-'
            if step((i, j+1), 'l', cur_step + 1):
                return True
            board[i][j] = '.'
        if up == '.':
            board[i][j] = 'J'
            if step((i+1, j), 'd', cur_step + 1):
                return True
            board[i][j] = '.'
        return False
    if last == 'r':
        if up == '.':
            board[i][j] = 'L'
            if step((i-1,j), 'd', cur_step + 1):
                return True
            board[i][j] = '.'
        if left == '.':
            board[i][j] = '-'
            if step((i, j-1), 'r', cur_step + 1):
                return True
            board[i][j] = '.'
        if down == '.':
            board[i][j] = 'F'
            if step((i+1, j), 'u', cur_step + 1):
                return True
            board[i][j] = '.'
        return False
    if last == 'u':
        if left == '.':
            board[i][j] = 'J'
            if step((i, j-1), 'r', cur_step + 1):
                return True
            board[i][j] = '.'
        if down == '.':
            board[i][j] = '|'
            if step((i+1, j), 'u', cur_step + 1):
                return True
            board[i][j] = '.'
        if right == '.':
            board[i][j] = 'L'
            if step((i, j+1), 'l', cur_step + 1):
                return True
            board[i][j] = '.'
        return False
    if last == 'd':
        if right == '.':
            board[i][j] = 'F'
            if step((i, j+1), 'l', cur_step + 1):
                return True
            board[i][j] = '.'
        if up == '.':
            board[i][j] = '|'
            if step((i-1,j), 'd', cur_step + 1):
                return True
            board[i][j] = '.'
        if left == '.':
            board[i][j] = '7'
            if step((i,j-1), 'r', cur_step + 1):
                return True
            board[i][j] = '.'
        return False
    return False

i,j = start
left = '#' if j == 0 else board[i][j-1]
right = '#' if j == m-1 else board[i][j+1]
up = '#' if i == 0 else board[i-1][j]
down = '#' if i == n-1 else board[i+1][j]

l = left in horleft
r = right in horright
u = up in vertop
d = down in verbot

last = 42
if l:
    last = 'l'
if r:
    last = 'r'
if u:
    last = 'u'
if d:
    last = 'd'

print (start, last)
print_board(board)
step(start, last, 0)
print_board(board)

#print_board(board)

trace_cost = { '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '#': 0, '.': 0}
total_cost = 0

base_factor = 1
for i in range(n):
    for j in range(m):
        factor = base_factor + i + (j * 1000)
        #print (i, j, board[i][j], trace_cost[board[i][j]], factor)
        total_cost += factor * trace_cost[board[i][j]]

print (total_cost)

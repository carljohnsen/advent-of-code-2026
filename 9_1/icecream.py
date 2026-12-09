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

trace_cost = { '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '#': 0, '.': 0}
total_cost = 0

base_factor = 1
for i in range(n):
    for j in range(m):
        factor = base_factor + i + (j * 1000)
        #print (i, j, board[i][j], trace_cost[board[i][j]], factor)
        total_cost += factor * trace_cost[board[i][j]]

print (total_cost)

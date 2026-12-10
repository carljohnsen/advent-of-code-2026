import math

# Read the boards
boards = []
board = []
last = input()
while True:
    if last != '':
        board.append(list(last))
    else:
        boards.append(board)
        board = []

    try:
        last = input()
    except EOFError:
        break
boards.append(board)

# Find all of the sink and sources
starts = []
stops = []
for board in boards:
    start = []
    stop = []
    for i in range(len(board[0])):
        if board[1][i] == '@':
            start.append(i)
        if board[-2][i] == 'S':
            stop.append(i)
    starts.append(start)
    stops.append(stop)

def vadd(a, b):
    return a[0] + b[0], a[1] + b[1]

def dist(a, b):
    return math.sqrt((b[0] - a[0])**2 + (b[1] - a[1])**2)

# left right up down
offsets = [(0, -1), (0,1), (-1,0), (1,0)]

def solve(board, start, stop, visited):
    if board[start[0]][start[1]] == 'S':
        return len(visited)
    candidates = list(map(lambda x: vadd(start, x), offsets))
    for i in reversed(range(len(candidates))):
        c = candidates[i]
        if board[c[0]][c[1]] == '#':
            del candidates[i]
        elif c in visited:
            del candidates[i]
    newvisited = visited.union([start])
    if len(candidates) == 0:
        return math.inf
    return min([solve(board, c, stop, newvisited) for c in candidates])

    # Do I need to sort by dist? Or just brute it?
    if len(candidates) == 1:
        return solve(board, candidates[0], stop, newvisited)
    dists = list(map(lambda x: dist(x, stop), candidates))
    return min([solve(board, c, stop, newvisited) for _, c in sorted(zip(dists, candidates))])

mults = 1
for i in range(len(boards)):
    sums = 0
    for j in range(len(starts[i])):
        sums += solve(boards[i], (1,starts[i][j]), (len(boards[i])-2,stops[i][j]), set())
    mults *= sums
print (mults)

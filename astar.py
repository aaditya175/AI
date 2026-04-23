from heapq import heappush, heappop

start = (1,2,3,4,0,5,6,7,8)
goal  = (1,2,3,4,5,0,6,7,8)

def heuristic(state):
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != goal[i])

def get_moves(state):
    pos = state.index(0)
    moves = []

    if pos not in [0,1,2]: moves.append(pos-3)
    if pos not in [6,7,8]: moves.append(pos+3)
    if pos not in [0,3,6]: moves.append(pos-1)
    if pos not in [2,5,8]: moves.append(pos+1)

    result = []
    for m in moves:
        new = list(state)
        new[pos], new[m] = new[m], new[pos]
        result.append(tuple(new))
    return result

def astar():
    pq = []
    heappush(pq, (heuristic(start), 0, start))
    visited = set()

    while pq:
        f, g, state = heappop(pq)

        if state == goal:
            print("Goal Reached")
            return

        if state in visited:
            continue
        visited.add(state)

        for move in get_moves(state):
            heappush(pq, (g + 1 + heuristic(move), g + 1, move))

astar()
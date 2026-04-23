from collections import deque

start = (1,2,3,4,0,5,6,7,8)
goal = (1,2,3,4,5,0,6,7,8)

def moves(state):
    pos = state.index(0)
    res = []
    swap_pos = []

    if pos not in [0,1,2]: swap_pos.append(pos-3)
    if pos not in [6,7,8]: swap_pos.append(pos+3)
    if pos not in [0,3,6]: swap_pos.append(pos-1)
    if pos not in [2,5,8]: swap_pos.append(pos+1)

    for p in swap_pos:
        new = list(state)
        new[pos], new[p] = new[p], new[pos]
        res.append(tuple(new))

    return res

q = deque([(start,[])])
visited = set()

while q:
    state,path = q.popleft()

    if state == goal:
        print("Goal Reached")
        break

    if state in visited:
        continue

    visited.add(state)

    for m in moves(state):
        q.append((m,path+[state]))
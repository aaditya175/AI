from collections import deque

def water_jug():
    cap1, cap2 = 4, 3
    target = 2

    visited = set()
    q = deque()
    q.append((0, 0, []))

    while q:
        x, y, path = q.popleft()

        if (x, y) in visited:
            continue

        visited.add((x, y))
        path = path + [(x, y)]

        if x == target or y == target:
            print("Steps:")
            for step in path:
                print(step)
            return

        next_states = []
        next_states.append((cap1, y))
        next_states.append((x, cap2))
        next_states.append((0, y))
        next_states.append((x, 0))

        d = min(x, cap2 - y)
        next_states.append((x - d, y + d))

        d = min(y, cap1 - x)
        next_states.append((x + d, y - d))

        for state in next_states:
            if state not in visited:
                q.append((state[0], state[1], path))

    print("NO solution")

water_jug()
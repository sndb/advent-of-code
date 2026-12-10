from collections import deque
from heapq import heappop, heappush
from math import prod, inf

regions = [part.splitlines() for part in open(0).read().split("\n\n")]

def solve(grid):
    robots = tuple((r, c) for r, row in enumerate(grid) for c, v in enumerate(row) if v == "@")
    goals = {(r, c) for r, row in enumerate(grid) for c, v in enumerate(row) if v == "S"}

    dist = {g: 0 for g in goals}
    queue = deque(goals)
    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))

    pq = [(0, 0, robots)]
    best = {robots: 0}
    while pq:
        _, steps, state = heappop(pq)
        if steps > best.get(state, inf):
            continue
        if set(state) <= goals:
            return steps

        new_steps = steps + 1
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            new_state = tuple(
                (nr, nc) if grid[nr := rr + dr][nc := rc + dc] != "#" else (rr, rc)
                for rr, rc in state
            )
            if new_steps < best.get(new_state, inf):
                best[new_state] = new_steps
                rem = max(dist[pos] for pos in new_state)
                heappush(pq, (new_steps + rem, new_steps, new_state))

    return 0

print(prod(solve(grid) for grid in regions))

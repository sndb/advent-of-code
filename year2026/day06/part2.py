from collections import defaultdict

connections = defaultdict(set)

for line in open(0).read().splitlines():
    l, r = line.split("-")
    for x in r.split(","):
        connections[int(l)].add(int(x))
        connections[int(x)].add(int(l))

size = int(len(connections) ** 0.5)
grid = [[None] * size for _ in range(size)]
grid[0][0] = next(u for u in connections if len(connections[u]) == 2)
grid[0][1] = next(iter(connections[grid[0][0]]))

for i in range(2, size):
    grid[0][i] = next(u for u in connections[grid[0][i - 1]] - {grid[0][i - 2]} if len(connections[u]) <= 3)

seen = set(grid[0])

for r in range(1, size):
    for c in range(size):
        grid[r][c] = next(iter(connections[grid[r - 1][c]] - seen))
        seen.add(grid[r][c])

grid = grid[::-1]

for _ in range(4):
    r1, c1 = next((r, c) for r in range(size) for c in range(size) if grid[r][c] == 1)
    r2, c2 = next((r, c) for r in range(size) for c in range(size) if grid[r][c] == 2)
    r3, c3 = next((r, c) for r in range(size) for c in range(size) if grid[r][c] == 3)
    if (r1 - r2, c1 - c2, r1 - r3, c1 - c3) == (47 - 29, 30 - 59, 47 - 56, 30 - 35):
        r2026, c2026 = next((r, c) for r in range(size) for c in range(size) if grid[r][c] == 2026)
        print(f"{r2026 + 47 - r1},{c2026 + 30 - c1}")
        break

    grid = [list(c) for c in zip(*grid)][::-1]

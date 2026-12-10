from math import prod

regions = [part.splitlines() for part in open(0).read().split("\n\n")]

def solve(grid):
    return sum(
        solve_for(grid, r, c)
        for r, row in enumerate(grid)
        for c, v in enumerate(row)
        if v == "@"
    )

def solve_for(grid, r, c):
    steps = 0
    queue = [(r, c)]
    seen = set()

    while queue:
        new_queue = []

        for r, c in queue:
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if grid[nr][nc] == "S":
                    return steps + 1
                if grid[nr][nc] == "." and (nr, nc) not in seen:
                    new_queue.append((nr, nc))
                    seen.add((nr, nc))

        queue = new_queue
        steps += 1

    return 0

print(prod(solve(grid) for grid in regions))

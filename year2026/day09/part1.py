grid = list(map(list, open(0).read().splitlines()))
rows, cols = len(grid), len(grid[0])

connectors = {
    frozenset({"u", "d"}): "|",
    frozenset({"l", "r"}): "-",
    frozenset({"d", "r"}): "F",
    frozenset({"d", "l"}): "7",
    frozenset({"u", "r"}): "L",
    frozenset({"u", "l"}): "J",
}

deltas = {
    "u": (-1, 0),
    "d": (1, 0),
    "l": (0, -1),
    "r": (0, 1),
}

times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

while True:
    progress = False

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == ".":
                conns = set()
                if r - 1 >= 0   and grid[r - 1][c] in ".|F7": conns.add("u")
                if r + 1 < rows and grid[r + 1][c] in ".|LJ": conns.add("d")
                if c - 1 >= 0   and grid[r][c - 1] in ".-FL": conns.add("l")
                if c + 1 < cols and grid[r][c + 1] in ".-7J": conns.add("r")

                if len(conns) > 2:
                    for dir in "udlr":
                        dr, dc = deltas[dir]
                        nr, nc = r + dr, c + dc
                        if dir in conns and grid[nr][nc] == ".":
                            conns.remove(dir)

                if len(conns) == 2:
                    grid[r][c] = connectors[frozenset(conns)]
                    progress = True

    if not progress:
        break

result = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] in times:
            result += times[grid[r][c]] * (1 + r + 1000 * c)

print(result)

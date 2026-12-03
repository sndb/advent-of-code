grid = open(0).read().splitlines()
size = len(grid)

squares = 0

for r in range(size):
    for c in range(size):
        for d in range(1, min(size - r, size - c)):
            pts = ((r, c), (r, c + d), (r + d, c), (r + d, c + d))
            squares += all(grid[r][c] == "#" for r, c in pts)

print(squares)

grid = open(0).read().splitlines()
size = len(grid)

trees = {(r, c) for r in range(size) for c in range(size) if grid[r][c] == "#"}

squares = 0

for r in range(size):
    for c in range(size):
        for dr in range(1, size):
            if r + dr >= size or c - dr < 0:
                break
            for dc in range(size):
                squares += {
                    (r, c),
                    (r + dr, c + dc),
                    (r + dc, c - dr),
                    (r + dr + dc, c - dr + dc),
                } <= trees

print(squares)

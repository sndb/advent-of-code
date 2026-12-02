def dist(u, v):
    pattern = "roygbv"
    i, j = pattern.index(u), pattern.index(v)
    return j - i if j > i else j + len(pattern) - i

program = {}

for x in input():
    program[x] = program.get(x, 0) + 1

curr = "r"
total = 0

while True:
    max_d = 0
    best = None
    for x, c in program.items():
        if c > 0:
            d = dist(curr, x)
            if d > max_d:
                max_d = d
                best = x

    if best is None:
        break

    program[best] -= 1
    total += max_d
    curr = best

print(total)

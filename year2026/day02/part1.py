def dist(u, v):
    pattern = "roygbv"
    i, j = pattern.index(u), pattern.index(v)
    return j - i if j > i else j + len(pattern) - i

curr = "r"
total = 0

for x in input():
    total += dist(curr, x)
    curr = x

print(total)

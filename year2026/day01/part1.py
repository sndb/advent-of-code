counts = {}

for x in map(int, open(0).read().splitlines()):
    counts[x] = counts.get(x, 0) + 1

v = sorted(counts.keys(), key=lambda x: counts[x])
print(v[-1] * v[-2] * v[-3])

lines = open(0).read().splitlines()

seed = lines[0].split()[1]
start = int(lines[1].split()[2])
length = int(lines[2].split()[2])

n = 0
while len(seed) < start + length:
    seed += seed[n : 2 * n + 1][::-1]
    n += 1

print(seed[start - 1 :][:length])

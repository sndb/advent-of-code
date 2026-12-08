lines = open(0).read().splitlines()

seed = lines[0].split()[1]
start = int(lines[1].split()[2]) + 100000000000000
length = int(lines[2].split()[2])

def char_at(idx):
    if idx <= len(seed):
        return seed[idx - 1]

    step = 1
    length = len(seed)
    while True:
        next_length = length + step
        if idx <= next_length:
            break
        length = next_length
        step += 1

    pos = idx - length
    src = 2 * step - pos
    return char_at(src)

print("".join(char_at(start + i) for i in range(length)))

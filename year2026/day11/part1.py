acc = 2026

for line in open(0).read().splitlines():
    parts = line.split()

    if "if" in parts:
        cond, y = parts[7], int(parts[8])
        if cond == "<" and acc >= y or cond == ">" and acc <= y:
            continue

    op = parts[3]
    if op == "+":
        x = int(parts[4])
        acc = acc + x
    else:
        x = int(parts[2])
        acc = x - acc

print(acc)

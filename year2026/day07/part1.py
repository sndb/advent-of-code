locs = {}

for line in open(0).read().splitlines():
    parts = line.split()
    name = parts[0]
    if "at" in parts:
        locs[name] = ("at", *map(int, parts[3].split(",")))
    elif "from" in parts:
        locs[name] = ("from", parts[4], *map(int, parts[2].split(",")))
    elif "between" in parts:
        locs[name] = ("between", parts[3], parts[5])

def position(name):
    loc = locs[name]
    typ = loc[0]
    if typ == "at":
        return loc[1:]
    elif typ == "from":
        p, dx, dy = loc[1:]
        x, y = position(p)
        return (x + dx, y + dy)
    elif typ == "between":
        p1, p2 = loc[1:]
        x1, y1 = position(p1)
        x2, y2 = position(p2)
        return ((x1 + x2) // 2, (y1 + y2) // 2)

print(",".join(map(str, position("SHOVEL"))))

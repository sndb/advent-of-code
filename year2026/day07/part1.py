locations = {}

for line in open(0).read().splitlines():
    match line.split():
        case [name, "is", "at", xy]:
            locations[name] = ("at", *map(int, xy.split(",")))
        case [name, "is", dxy, "from", src]:
            locations[name] = ("from", src, *map(int, dxy.split(",")))
        case [name, "is", "between", a, "and", b]:
            locations[name] = ("between", a, b)

def locate(name):
    match locations[name]:
        case ("at", x, y):
            return (x, y)
        case ("from", p, dx, dy):
            x, y = locate(p)
            return (x + dx, y + dy)
        case ("between", p1, p2):
            x1, y1 = locate(p1)
            x2, y2 = locate(p2)
            return ((x1 + x2) // 2, (y1 + y2) // 2)

print(",".join(map(str, locate("SHOVEL"))))

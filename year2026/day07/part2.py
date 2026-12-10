import z3

s = z3.Solver()

def v(name, axis):
    return z3.Real(f"{name}_{axis}")

for line in open(0).read().splitlines():
    match line.split():
        case [name, "is", "at", xy]:
            x, y = map(int, xy.split(","))
            s.add(v(name, "x") == x)
            s.add(v(name, "y") == y)
        case [name, "is", dxy, "from", base]:
            dx, dy = map(int, dxy.split(","))
            s.add(v(name, "x") == v(base, "x") + dx)
            s.add(v(name, "y") == v(base, "y") + dy)
        case [name, "is", "between", a, "and", b]:
            s.add(2 * v(name, "x") == v(a, "x") + v(b, "x"))
            s.add(2 * v(name, "y") == v(a, "y") + v(b, "y"))

if s.check() == z3.sat:
    m = s.model()
    print(f"{m[v('X', 'x')]},{m[v('X', 'y')]}")

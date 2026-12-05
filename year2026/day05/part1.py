ops = []

for op in open(0).read().split():
    if op[1] == "*":
        ops.append(lambda x, a=op[2]: x * int(a))
    elif op[1] == "/":
        ops.append(lambda x, a=op[2]: x // int(a))
    elif op[2] == "-":
        ops.append(lambda x, a=op[1], b=op[4]: int(str(x).replace(a, b)))
    elif op == "[oct]":
        ops.append(lambda x: int(f"{x:o}"))
    elif op == "[bksp]":
        ops.append(lambda x: x // 10)
    else:
        ops.append(lambda x, a=op[1]: x * 10 + int(a))

def numbers(n):
    if n == 0:
        yield 0
    else:
        for x in numbers(n - 1):
            for op in ops:
                yield op(x)

print(sum(set(numbers(3))))

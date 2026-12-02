from math import inf
from functools import cache
from itertools import combinations
from collections import defaultdict

def solve(buttons: list[tuple[bool, ...]], joltages: tuple[int, ...]):
    patterns = defaultdict(dict)
    for r in range(len(buttons) + 1):
        for c in combinations(buttons, r):
            pattern = tuple(map(sum, zip((0,) * len(joltages), *c)))
            patterns[tuple(j % 2 for j in pattern)].setdefault(pattern, r)

    @cache
    def minimize_presses(joltages: tuple[int, ...]):
        if all(j == 0 for j in joltages):
            return 0

        result = inf
        for pattern, presses in patterns[tuple(j % 2 for j in joltages)].items():
            if all(a >= b for a, b in zip(joltages, pattern)):
                halved = tuple((a - b) // 2 for a, b in zip(joltages, pattern))
                result = min(result, presses + 2 * minimize_presses(halved))
        return result

    return minimize_presses(joltages)

result = 0
for line in open(0).read().splitlines():
    _, *buttons, joltages = line.split()
    joltages = tuple(int(x) for x in joltages[1:-1].split(","))
    buttons = [[int(j) for j in b[1:-1].split(",")] for b in buttons]
    buttons = [tuple(j in b for j in range(len(joltages))) for b in buttons]
    result += solve(buttons, joltages)
print(result)

# Credit: tenthmascot
# https://www.reddit.com/r/adventofcode/comments/1pk87hl/2025_day_10_part_2_bifurcate_your_way_to_victory/

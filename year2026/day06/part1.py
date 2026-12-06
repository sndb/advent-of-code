from collections import defaultdict

graph = defaultdict(list)

for line in open(0).read().splitlines():
    p1, p2 = line.split("-")
    for s in p2.split(","):
        u, v = int(p1), int(s)
        graph[u].append(v)
        graph[v].append(u)

def dist(u, v):
    steps = 0
    queue = [u]
    seen = {u}
    while queue:
        next_queue = []
        for q in queue:
            if q == v:
                return steps
            for n in graph[q]:
                if n not in seen:
                    seen.add(n)
                    next_queue.append(n)
        queue = next_queue
        steps += 1
    return -1

corners = {u for u, ns in graph.items() if len(ns) == 2}
interior = {u for u, ns in graph.items() if len(ns) == 4}

for u in interior:
    if len({dist(u, v) for v in corners}) == 1:
        print(u)
        break

total = 0

for barcode in open(0).read().splitlines():
    for n in range(1, len(barcode) + 1):
        buckets = [set() for _ in range(n)]
        for i, c in enumerate(barcode):
            buckets[i % n].add(c)
        if all(len(b - {"?"}) <= 1 for b in buckets):
            total += n
            break

print(total)

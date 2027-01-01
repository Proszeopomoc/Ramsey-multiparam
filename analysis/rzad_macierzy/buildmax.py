"""Maksima liczby niebieskich klik w grafach typu (3, b+1)."""
from collections import defaultdict

from male import add, cliques, diagonal, iso, labels


def mx(b):
    graphs = [()]
    n = 0
    profiles = []
    while graphs:
        out = defaultdict(list)
        best = [0] * b
        for graph in graphs:
            blue = tuple(((1 << n) - 1) ^ mask ^ (1 << i)
                         for i, mask in enumerate(graph))
            for j in range(b):
                best[j] = max(best[j], sum(1 for _ in cliques(blue, j)))

            for red_set, conflicts in diagonal(graph, 3, b + 1):
                if conflicts:
                    continue
                new = add(graph, red_set)
                key, classes = labels(new)
                bucket = out[key]
                if not any(iso(new, old, classes, c) for old, c in bucket):
                    bucket.append((new, classes))
        profiles.append(best)
        graphs = [g for bucket in out.values() for g, _ in bucket]
        n += 1
    return profiles


if __name__ == "__main__":
    print({b: mx(b) for b in (3, 4)})

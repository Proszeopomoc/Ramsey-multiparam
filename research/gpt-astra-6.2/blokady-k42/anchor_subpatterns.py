"""Common rooted subpatterns of all admissible oriented 4-by-4 anchors."""
from functools import lru_cache
from itertools import combinations, permutations
from anchor_shapes import shape_table


@lru_cache(None)
def canonical(rows, ncols):
    return min(tuple(sorted(sum(((r >> j) & 1) << i for i,j in enumerate(order)) for r in rows))
               for order in permutations(range(ncols)))


def compute():
    _,counts=shape_table()
    out=[]
    for a in range(1,5):
        for b in range(1,5):
            common=None
            for mask in counts:
                possible=set()
                for cols in combinations(range(4),b):
                    rows=[sum(((mask >> (4*i+j)) & 1) << k for k,j in enumerate(cols)) for i in range(4)]
                    possible.update(canonical(group,b) for group in combinations(rows,a))
                common=possible if common is None else common & possible
                if not common:break
            out.append((a,b,sorted(common)))
    return out


if __name__=="__main__":
    for a,b,common in compute():
        print(a,b,common)

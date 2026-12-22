"""Count cross-edge patterns of two *marked* disjoint induced C5s by Burnside."""
from collections import Counter
from itertools import product


def fixed(mult1, mult2, shift1, shift2, swap, flip):
    permutation=[]
    for i,j in product(range(5),repeat=2):
        a=(mult1*i+shift1)%5
        b=(mult2*j+shift2)%5
        permutation.append(5*b+a if swap else 5*a+b)
    unseen=set(range(25))
    count=0
    while unseen:
        u=next(iter(unseen))
        length=0
        while u in unseen:
            unseen.remove(u)
            u=permutation[u]
            length+=1
        if flip and length%2:
            return 0
        count+=1
    return 2**count


def orbit_count(allow_swap,allow_flip):
    histogram=Counter()
    for swap in range(1+allow_swap):
        for flip in range(1+allow_flip):
            # Multiplication by ±2 interchanges sides and diagonals of each C5.
            multipliers=(2,3) if flip else (1,4)
            for m1,m2 in product(multipliers,repeat=2):
                for a,b in product(range(5),repeat=2):
                    histogram[fixed(m1,m2,a,b,swap,flip)]+=1
    total=sum(k*n for k,n in histogram.items())
    size=sum(histogram.values())
    assert total%size==0
    return total//size,size


if __name__=="__main__":
    for swap,flip in [(False,False),(True,False),(True,True)]:
        print(swap,flip,orbit_count(swap,flip))

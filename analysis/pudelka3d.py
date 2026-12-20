# Extending the box decomposition: 1 vertex -> 2 boxes, 1 edge -> 4, a triangle -> 8,
# a K4 -> 16.  Each box is a smaller Ramsey family with a provable cap.
# C = cap on a (4,5)/(5,4) box: 28 unconditional (our pure sieve), 24 if R(4,5)=25.
def caps(C):
    return {
 1: ("one vertex u", [("red nbhd  : (4,5)", C), ("blue nbhd : (5,4)", C)]),
 2: ("one red edge uv", [("RR : (3,5)", 13), ("RB : (4,4)", 17), ("BR : (4,4)", 17), ("BB : (5,4)", C)]),
 3: ("a red triangle uvw", [("RRR: no red edge, blue clique, no blue K5", 4),
                            ("RRB: (3,4)", 8), ("RBR: (3,4)", 8), ("BRR: (3,4)", 8),
                            ("RBB: (4,4)", 17), ("BRB: (4,4)", 17), ("BBR: (4,4)", 17),
                            ("BBB: (5,4)", C)]),
 4: ("a red K4", [("RRRR: + the K4 = red K5", 0),
                  ("three R one B: no red edge, no blue K4", 3),("",3),("",3),("",3),
                  *[("two R two B: (3,4)", 8)] * 6,
                  *[("one R three B: (4,4)", 17)] * 4,
                  ("BBBB: (5,4)", C)])}
print("Correction by GPT Astra 6.2, 2026-12-20")
print("In a red anchor, all red neighbours in the anchor extend a red clique,")
print("but at most one blue neighbour in the anchor can extend a blue clique.")
print("Triangle RBB: 8 -> 17. K4 RRBB: 5 -> 8. K4 RBBB: 3 -> 17 (all permutations).")
print("Witness: data/r55_42some.g6, first graph, zero-based indices.")
print("Red anchor (1,4,7,8), RBBB vertices (10,11,17,33).")
for C,lab in [(28,"unconditional"),(24,"with R(4,5)=25")]:
    print(f"\n=== caps {lab} (a (4,5)-box holds at most {C}) ===")
    print(" k | structure fixed      | boxes | sum of caps | bound on n")
    for k,(name,bl) in caps(C).items():
        s=sum(c for _,c in bl)
        print(f" {k} | {name:20s} | {len(bl):5d} | {s:11d} | n <= {k+s}")
print()
print("READING")
print("  The best decomposition is the SMALLEST one: a single vertex.")
print("  n <= 1 + 2C = 57 unconditional, 49 with R(4,5) = 25.")
print("  These bounds apply to the order n of a colouring avoiding monochromatic K5.")
print("  The corresponding upper bound on the Ramsey number is one larger.")
print("  Among these sums of separate box caps, one vertex gives the strongest bound.")
print()
print("  Effect of lowering C alone:")
for C in range(28, 20, -1):
    print(f"    C = {C} -> n <= {1+2*C}, R(5,5) <= {2+2*C}")

# Extending the box decomposition: 1 vertex -> 2 boxes, 1 edge -> 4, a triangle -> 8,
# a K4 -> 16.  Each box is a smaller Ramsey family with a provable cap.
# C = cap on a (4,5)/(5,4) box: 28 unconditional (our pure sieve), 24 if R(4,5)=25.
def caps(C):
    return {
 1: ("one vertex u", [("red nbhd  : (4,5)", C), ("blue nbhd : (5,4)", C)]),
 2: ("one red edge uv", [("RR : (3,5)", 13), ("RB : (4,4)", 17), ("BR : (4,4)", 17), ("BB : (5,4)", C)]),
 3: ("a red triangle uvw", [("RRR: no red edge, blue clique, no blue K5", 4),
                            ("RRB: (3,4)", 8), ("RBR: (3,4)", 8), ("BRR: (3,4)", 8),
                            ("RBB: (4,3)", 8), ("BRB: (4,3)", 8), ("BBR: (4,3)", 8),
                            ("BBB: (5,4)", C)]),
 4: ("a red K4", [("RRRR: + the K4 = red K5", 0),
                  ("three R one B: no red edge, no blue K4", 3),("",3),("",3),("",3),
                  ("two R two B: (3,3)", 5),("",5),("",5),("",5),("",5),("",5),
                  ("one R three B: no blue edge, red clique < K4", 3),("",3),("",3),("",3),
                  ("BBBB: (5,4)", C)])}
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
print("  That is exactly the Erdos-Szekeres step, and exactly the bound our Lean")
print("  sieve reaches (57).  Fixing more vertices makes it WORSE, because the number")
print("  of boxes doubles each time while the caps shrink only slowly.")
print()
print("  So 'going to 3D' here does not help: the geometry of the decomposition is")
print("  already optimal at one vertex.  The only way forward is to count BETTER")
print("  INSIDE the two boxes - which is precisely what the K4 identities do")
print("  (they lower the cap C from 28 towards its true value).")
print()
print("  Effect of lowering C alone:")
for C in [28,27,26,25,24,23,22,21]:
    print(f"    C = {C} -> R(5,5) <= {1+2*C}")

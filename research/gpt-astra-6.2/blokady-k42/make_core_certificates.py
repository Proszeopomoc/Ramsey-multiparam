"""Generate Lean proof certificates for the two fixed induced C41 cores."""
from itertools import combinations, product
from pathlib import Path

DISTANCES = {2, 3, 4, 6, 7, 9, 10, 11, 15, 16}


def certificate(removed, name):
    keep = [i for i in range(41) if i not in removed]

    def colour(i, j):
        d = abs(keep[i] - keep[j])
        return int(min(d, 41 - d) in DISTANCES)

    def monochromatic(k):
        for vertices in combinations(range(37), k):
            colours = {colour(i, j) for i, j in combinations(vertices, 2)}
            if len(colours) == 1:
                yield vertices, colours.pop(), sum(1 << i for i in vertices)

    quads = list(monochromatic(4))
    triangles = list(monochromatic(3))
    profiles = []
    full = (1 << 37) - 1
    truth = ["false", "true"]

    def tree(red, blue):
        best = (38, 0)
        free = full ^ (red | blue)
        for q, k, mask in quads:
            if mask & (blue if k else red):
                continue
            left = mask & free
            if not left:
                return f"(.dead ⟨{','.join(map(str, q))}⟩ {truth[k]})"
            best = min(best, (left.bit_count(), left & -left))
        if not free:
            profiles.append(red)
            return f"(.leaf {red})"
        pos = best[1] or free & -free
        return f"(.split {pos.bit_length()-1} {tree(red, blue | pos)} {tree(red | pos, blue)})"

    witness_tree = tree(0, 0)
    ps = sorted(profiles)
    witnesses = {}
    edges = []
    for i, p in enumerate(ps):
        for j, q in enumerate(ps):
            for k in (0, 1):
                common = p & q if k else full & ~(p | q)
                witnesses[i, j, k] = next((t for t, c, m in triangles if c == k and m & common == m), None)
            if i <= j and any(witnesses[i, j, k] is None for k in (0, 1)):
                edges.append((i, j))
    classes = next(b for b in product(range(4), repeat=len(ps)) if all(b[i] != b[j] for i, j in edges))
    lines = ["import RamseyCore.ProfileCertificate", "", "namespace RamseyCore.ProfileCertificate." + name,
             "set_option maxRecDepth 8192", "set_option maxHeartbeats 5000000",
             f"def labels : List Nat := {keep}", "def graph : Old := fun i j => colour41 (labels[i.val]!) (labels[j.val]!)",
             f"def profiles : List Nat := {ps}", "def tree : Tree := " + witness_tree,
             "def bucket : Nat → Fin 4"]
    lines.extend(f"  | {p} => {b}" for p, b in zip(ps, classes))
    lines.extend(["  | _ => 0", "def witness : Nat → Nat → Bool → Triple"])
    for i, p in enumerate(ps):
        for j, q in enumerate(ps):
            if classes[i] != classes[j]:
                continue
            for k in (0, 1):
                t = witnesses[i, j, k]
                assert t is not None
                lines.append(f"  | {p}, {q}, {truth[k]} => ⟨{','.join(map(str,t))}⟩")
    lines += ["  | _, _, _ => ⟨0,0,0⟩", """
def rejects (p q : Nat) (k : Bool) : Bool :=
  let t := witness p q k
  three graph t k && hits3 (bit p) t k && hits3 (bit q) t k

theorem no_five : ¬ FiveFit graph := by
  apply four_classes graph profiles tree (by decide +kernel) bucket
  have table : profiles.all (fun p => profiles.all (fun q =>
      bucket p != bucket q || (rejects p q false && rejects p q true))) = true := by decide +kernel
  intro p hp q hq eq k hk
  have pair := List.all_eq_true.mp (List.all_eq_true.mp table p hp) q hq
  simp [eq] at pair
  have h : rejects p q k = true := by cases k <;> first | exact pair.1 | exact pair.2
  simp only [rejects, Bool.and_eq_true] at h
  obtain ⟨⟨a,b⟩,c⟩ := h
  exact hk (witness p q k) a b c
""", "end RamseyCore.ProfileCertificate." + name]
    Path(name + ".lean").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(name, "profiles", len(ps), "edges", len(edges), "nodes", witness_tree.count("(."))


if __name__ == "__main__":
    certificate({0, 2, 9, 20}, "Core37Scattered")
    certificate({37, 38, 39, 40}, "Core37Consecutive")

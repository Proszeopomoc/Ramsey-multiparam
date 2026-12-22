"""Generate and kernel-check one certificate per graph6 row.

Run from repository root with --lean set to the Lean executable.
Use a build with ProfileGraph43.olean on LEAN_PATH.
"""
import argparse
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import subprocess
from time import perf_counter
from anchor_shapes import adjacency


def lean_source(row, item):
    name = f"Row{item['row']:03}"
    red, blue = adjacency(row)
    full = (1 << 37)-1
    gs = [[a & full for a in g[:37]] for g in (blue,red)]
    triangles = []
    quads = []
    for k,g in enumerate(gs):
        for a,b,c in combinations(range(37),3):
            if (g[a]>>b & g[a]>>c & g[b]>>c) & 1:
                bits=(1<<a)|(1<<b)|(1<<c)
                triangles.append(((a,b,c),k,bits))
                rest=g[a]&g[b]&g[c]&(-2 << c)
                while rest:
                    v=rest & -rest
                    quads.append(((a,b,c,v.bit_length()-1),k,bits|v))
                    rest ^= v

    # Both branches are explicit. A terminal contradiction names four old vertices.
    profiles=set()
    truth=("false","true")
    def tree(r,b,active):
        if not active and r|b==full:
            profiles.add(r)
            return f"(.leaf {r})"
        free=full ^ (r|b)
        short=38
        pos=0
        live=[]
        for q,k,m in active:
            if m & (b if k else r):
                continue
            left=m&free
            if not left:
                return f"(.dead ⟨{','.join(map(str,q))}⟩ {truth[k]})"
            live.append((q,k,m))
            if left.bit_count()<short:
                short=left.bit_count()
                pos=left & -left
        if not free:
            profiles.add(r)
            return f"(.leaf {r})"
        pos=pos or free & -free
        return f"(.split {pos.bit_length()-1} {tree(r,b|pos,live)} {tree(r|pos,b,live)})"

    tree_term=tree(0,0,quads)
    masks=item["masks"]
    assert item["result"]=="blocked" and profiles==set(masks)
    groups=item["classes"]
    rows=[a&full for a in red[:37]]
    src=["import RamseyCore.ProfileGraph43","namespace RamseyCore.ProfileCertificate."+name,
         "set_option maxHeartbeats 100000000","set_option maxRecDepth 8192",
         f"def rows : Array Nat := #{rows}",
         "def graph : Old := fun i j => rows[i.val]!.testBit j.val",
         f"def profiles : List Nat := {masks}","def cert : Tree := "+tree_term,
         "def bucket : Nat → Fin 5"]
    src.extend(f"  | {p} => {b}" for p,b in zip(masks,groups))
    src.extend(["  | _ => 0","def tris (b : Fin 5) (k : Bool) : List Triple := match b.val,k with"])
    for group in range(5):
        ms=[p for p,t in zip(masks,groups) if t==group]
        pairs=list(combinations_with_replacement(ms,2))
        for k in (0,1):
            remaining=(1<<len(pairs))-1
            choices=[]
            for tri,c,mask in triangles:
                if c!=k:continue
                indices=sum(1<<n for n,(p,q) in enumerate(pairs)
                            if mask & (full ^ (p&q) if k else p|q)==0)
                if indices:choices.append((indices,tri))
            selected=[]
            while remaining:
                indices,tri=max(choices,key=lambda e:(e[0]&remaining).bit_count())
                assert indices & remaining
                remaining &= ~indices
                selected.append("⟨"+",".join(map(str,tri))+"⟩")
            src.append(f"  | {group}, {truth[k]} => ["+",".join(selected)+"]")
    src.extend(["  | _, _ => []", "theorem no_six : ¬ SixFit graph := certified_six graph profiles cert bucket tris (by decide +kernel) (by decide +kernel)",
                "theorem no_extension (c : CoreCover43.Colour) (hc : Symm c) (h : ∀ i j : I37, i<j → c i.val j.val = graph i j) : CoreCover43.Mono5 c (List.range 43) := labelled_six_block graph no_six c hc h",
                "#print axioms no_extension","end RamseyCore.ProfileCertificate."+name])
    return "\n".join(src)+"\n"


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("graphs",type=Path)
    p.add_argument("audit",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("--lean")
    p.add_argument("--first",type=int,default=1)
    p.add_argument("--last",type=int,default=328)
    args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    rows=args.graphs.read_bytes().splitlines()
    items=list(map(json.loads,args.audit.read_text().splitlines()))
    assert len(items)==len(rows)
    for n in range(args.first,args.last+1):
        start=perf_counter()
        item=items[n-1]
        assert item["row"]==n
        src=lean_source(rows[n-1],item)
        path=(args.out/f"Row{n:03}.lean").resolve()
        path.write_bytes(src.encode())
        entry=dict(row=n,sha256=sha256(src.encode()).hexdigest())
        if args.lean:
            check=subprocess.run([args.lean,path.name],cwd=path.parent,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            output=check.stdout.decode("utf-8",errors="replace")
            (path.with_suffix(".log")).write_text(output,encoding="utf-8")
            entry["exit"]=check.returncode
            entry["axioms"]=output.strip()
        entry["seconds"]=round(perf_counter()-start,3)
        print(json.dumps(entry),flush=True)
        if entry.get("exit",0):raise SystemExit(1)


if __name__=="__main__":
    main()

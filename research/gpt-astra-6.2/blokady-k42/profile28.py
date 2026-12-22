"""Count 28th profiles surviving necessary one- and two-new-vertex constraints."""
from itertools import combinations
from pathlib import Path
import json
import sys
from anchor_shapes import adjacency
from triple_pentagon_profiles import ALL, YES, NO


def flags(anchor,g,cols,k):
    blocks=[]
    for ids in combinations(range(15),k):
        if all(g[anchor[i]]>>anchor[j]&1 for i,j in combinations(ids,2)):
            profiles=ALL
            for i in ids: profiles &= cols[i]
            blocks.append((sum(1<<i for i in ids),profiles))
    return blocks


def audit(row,entry, triple_test=False):
    red,blue=adjacency(row)
    anchor=sum(entry["cycles"],[])
    outside=[i for i in range(42) if i not in anchor]
    old=[sum((red[v]>>x&1)<<i for i,x in enumerate(anchor)) for v in outside]
    triangles=[]
    good=ALL
    for g,cols in [(blue,NO),(red,YES)]:
        triangles.append(flags(anchor,g,cols,3))
        for _,block in flags(anchor,g,cols,4):good &= ~block
    assert good.bit_count()==entry["one_vertex"]
    repeat=good
    def forbidden(tris,allowed):
        bad=0
        for mask,block in tris:
            if allowed & mask==mask: bad |= block
        return bad
    both=[]
    for tris in triangles:
        any_tri=0
        for _,p in tris:any_tri|=p
        both.append(any_tri)
    repeat &= ~(both[0]&both[1])
    assert repeat.bit_count()==entry["repeatable"]
    for p in old:
        good &= ~(forbidden(triangles[0],~p)&forbidden(triangles[1],p))
    unused=good
    for p in old: unused &= ~(1<<p)
    result=dict(row=entry["row"],survive=good.bit_count(),fresh=unused.bit_count(),
                example=(unused & -unused).bit_length()-1 if unused else None)

    if triple_test:
        # A Boolean variable is the colour from the candidate to old vertex i.
        # Forbid a pair of equal colours if two anchor vertices complete a K5.
        pair_rules=[]
        for k,g in enumerate((blue,red)):
            pairs=flags(anchor,g,(NO,YES)[k],2)
            for i,j in combinations(range(27),2):
                if not(g[outside[i]]>>outside[j]&1): continue
                common=(old[i]&old[j]) if k else ~(old[i]|old[j])
                pair_rules.append((i,j,k,forbidden(pairs,common)))
        unary=[(i,k,forbidden(triangles[k],p if k else ~p))
               for i,p in enumerate(old) for k in (0,1)]
        tested=passed=0
        final=[]
        while good:
            low=good & -good
            profile=low.bit_length()-1
            good ^= low
            reach=[1<<i for i in range(54)]
            for i,k,blocked in unary:
                if blocked>>profile&1:reach[2*i+k] |= 1<<(2*i+1-k)
            for i,j,k,blocked in pair_rules:
                if blocked>>profile&1:
                    reach[2*i+k] |= 1<<(2*j+1-k)
                    reach[2*j+k] |= 1<<(2*i+1-k)
            for j in range(54):
                bit=1<<j
                for i in range(54):
                    if reach[i]&bit: reach[i]|=reach[j]
            tested+=1
            feasible=not any((reach[i]>>(i+1)&1) and (reach[i+1]>>i&1) for i in range(0,54,2))
            if feasible:
                passed+=1
                forced=[i>>1 for i in range(54) if reach[i]>>(i^1)&1]
                # Enumerate exactly the assignments consistent with all implications.
                allowed=[]
                def visit(state):
                    if any(state>>(2*j)&3==3 for j in range(27)):return
                    j=next((j for j in range(27) if state>>(2*j)&3==0),None)
                    if j is not None:
                        for k in (0,1):visit(state|reach[2*j+k])
                        return
                    allowed.append(sum(((state>>(2*j+1))&1)<<j for j in range(27)))
                visit(0)
                quads=[(q,k,sum(i in anchor for i in q))
                       for q in combinations(range(42),4) for k,g in enumerate((blue,red))
                       if all((g[i]>>j)&1 for i,j in combinations(q,2))]
                histogram={}
                for assignment in allowed:
                    mask=sum(((profile>>i)&1)<<v for i,v in enumerate(anchor))
                    mask|=sum(((assignment>>i)&1)<<v for i,v in enumerate(outside))
                    conflicts=[t for q,k,t in quads if all((mask>>i)&1==k for i in q)]
                    assert all(t<=1 for t in conflicts)
                    key=str((conflicts.count(1),conflicts.count(0)))
                    histogram[key]=histogram.get(key,0)+1
                final.append(dict(profile=profile,forced=len(forced),assignments=len(allowed),
                                  conflict_histogram=histogram))
        result.update(triple_tested=tested,triple_passed=passed,final=final)
    return result


if __name__=="__main__":
    rows=Path(sys.argv[1]).read_bytes().splitlines()
    entries=list(map(json.loads,Path(sys.argv[2]).read_text().splitlines()))
    assert len(rows)==len(entries)==328
    if len(sys.argv)>3:
        i=int(sys.argv[3])-1
        print(json.dumps(audit(rows[i],entries[i],True)))
    else:
        for row,entry in zip(rows,entries): print(json.dumps(audit(row,entry)))

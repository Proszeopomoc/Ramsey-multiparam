# All groups of order 44 and 45, Cayley colourings searched exhaustively.
# 44 = 2^2*11: Z44, Z2xZ2xZ11, D22 (dihedral), Dic11 (dicyclic)  -> 4 groups
# 45 = 3^2*5 : Z45, Z3xZ3xZ5                                      -> 2 groups (both abelian)
import subprocess, sys
def run(name,els,mul):
    idx={e:i for i,e in enumerate(els)}; n=len(els)
    tab=[[idx[mul(a,b)] for b in els] for a in els]
    e=idx[mul(els[0],els[0])] if False else None
    # identity
    e=next(i for i in range(n) if all(tab[i][j]==j for j in range(n)))
    inv=[next(j for j in range(n) if tab[i][j]==e) for i in range(n)]
    cls=[-1]*n; c=0
    for i in range(n):
        if i==e or cls[i]>=0: continue
        cls[i]=c; cls[inv[i]]=c; c+=1
    inp=f"{n}\n"+"\n".join(" ".join(map(str,r)) for r in tab)+f"\n{c}\n"+" ".join(map(str,cls))+"\n"
    print(f"{name}: {n} elements, {c} inverse-classes -> 2^{c} colourings",flush=True)
    try:
        out=subprocess.run(['analysis/c/cayley','5'],input=inp,capture_output=True,text=True,timeout=1700)
        print("  "+out.stdout.strip().splitlines()[-1],flush=True)
    except subprocess.TimeoutExpired: print("  timeout",flush=True)
which=sys.argv[1]
if which=='45':
    run("Z45",            list(range(45)), lambda a,b:(a+b)%45)
    run("Z3 x Z3 x Z5",   [(a,b,c) for a in range(3) for b in range(3) for c in range(5)],
        lambda x,y:((x[0]+y[0])%3,(x[1]+y[1])%3,(x[2]+y[2])%5))
else:
    run("Z44",            list(range(44)), lambda a,b:(a+b)%44)
    run("Z2 x Z2 x Z11",  [(a,b,c) for a in range(2) for b in range(2) for c in range(11)],
        lambda x,y:((x[0]+y[0])%2,(x[1]+y[1])%2,(x[2]+y[2])%11))
    run("D22 (dihedral)", [(i,s) for s in range(2) for i in range(22)],
        lambda x,y:(((x[0]+y[0])%22,y[1]) if x[1]==0 else ((x[0]-y[0])%22,(1+y[1])%2)) if True else None)
    # Dic11: elements a^i b^j, a of order 22, b^2 = a^11, b a b^-1 = a^-1
    def dic(x,y):
        i,j=x; k,l=y
        if j==0: ii,jj=(i+k)%22, l
        else:    ii,jj=(i-k)%22, (1+l)%2
        if j==1 and l==1: ii=(ii+11)%22; jj=0
        return (ii,jj)
    run("Dic11 (dicyclic)",[(i,j) for j in range(2) for i in range(22)], dic)

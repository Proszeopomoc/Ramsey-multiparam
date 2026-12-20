# Groups of order 42 = 2*3*7.  Z42 is cyclic (already covered by the circulant sweep);
# the non-abelian ones give genuinely new Cayley colourings.
import subprocess
def group(r):
    # elements (a,b) in Z7 x Z6 with (a,b)*(c,d) = (a + r^b c, b+d)
    els=[(a,b) for b in range(6) for a in range(7)]
    idx={e:i for i,e in enumerate(els)}
    pw=[pow(r,b,7) for b in range(6)]
    tab=[[idx[((a+pw[b]*c)%7,(b+d)%6)] for (c,d) in els] for (a,b) in els]
    return els,idx,tab
for r,name in [(1,"Z42 (cykliczna)"),(6,"Z3 x D7"),(2,"Z2 x (Z7:Z3)"),(3,"F42 = Z7:Z6 (Frobenius)")]:
    els,idx,tab=group(r)
    n=len(els)
    # inverse classes: pair g with g^{-1}
    e=idx[(0,0)]
    inv=[next(j for j in range(n) if tab[i][j]==e) for i in range(n)]
    cls=[-1]*n; c=0
    for i in range(n):
        if i==e or cls[i]>=0: continue
        cls[i]=c; cls[inv[i]]=c; c+=1
    inp=f"{n}\n"+"\n".join(" ".join(map(str,row)) for row in tab)+f"\n{c}\n"+" ".join(map(str,cls))+"\n"
    print(f"\n{name}: {n} elements, {c} inverse-classes -> 2^{c} colourings",flush=True)
    try:
        out=subprocess.run(['analysis/c/cayley','5'],input=inp,capture_output=True,text=True,timeout=280)
        print(out.stdout.strip(),flush=True)
    except subprocess.TimeoutExpired: print("  timeout",flush=True)

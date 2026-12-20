# Ktore grafy krytyczne sa "pierwsze" (nierozkladalny wielomian charakterystyczny)?
import sys
from sympy import Matrix, symbols, factor_list
sys.path.insert(0,'analysis')
x=symbols('x')
def g6(line):
    s=[ord(c)-63 for c in line.strip()]; n=s[0]; bits=[]
    for v in s[1:]:
        for b in range(5,-1,-1): bits.append((v>>b)&1)
    A=[[0]*n for _ in range(n)]; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: A[i][j]=A[j][i]=1
            k+=1
    return A
def info(A):
    fl=factor_list(Matrix(A).charpoly(x).as_expr())[1]
    degs=sorted([f.as_poly(x).degree() for f,e in fl for _ in range(e)],reverse=True)
    return len(fl)==1 and fl[0][1]==1, degs
for f in sys.argv[1:]:
    try: L=[l for l in open(f'data/{f}.g6') if l.strip()]
    except: continue
    L=L[:400]
    pr=0; ex=None
    for l in L:
        p,d=info(g6(l)); pr+=p
        if ex is None or max(d)>max(ex): ex=d
    print(f"{f:8} grafow {len(L):4}  pierwszych (nierozkl.) {pr:4}   najwiekszy czynnik: st. {max(ex)} z {sum(ex)}", flush=True)

# Graf rodzi ciag: w_k = tr(A^k) (zamkniete spacery dlugosci k).
# Dokladne porownanie ciagow dla malych grafow krytycznych.
import sys, re
from sympy import Matrix, symbols, factor_list, Poly, degree, ZZ
x = symbols('x')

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
def circ(n,S):
    return [[1 if ((j-i)%n in S or (i-j)%n in S) and i!=j else 0 for j in range(n)] for i in range(n)]
def exoo():
    src=open('lean/RamseyCore/Exoo42.lean').read()
    arr=src.split('#[')[1].split(']')[0]
    m=[int(t) for t in re.findall(r'\d+',arr)]
    return [[1 if i!=j and (m[i]>>j)&1 else 0 for j in range(42)] for i in range(42)]
def compl(A):
    n=len(A); return [[0 if i==j else 1-A[i][j] for j in range(n)] for i in range(n)]

def analiza(name,A,K=8):
    M=Matrix(A); n=len(A)
    cp=M.charpoly(x).as_expr()
    fl=factor_list(cp)[1]
    # wielomian minimalny = iloczyn roznych czynnikow nierozkladalnych
    mp=1
    for f,e in fl: mp*=f
    mp=Poly(mp,x)
    c=[int(t) for t in mp.all_coeffs()]  # x^r + c1 x^{r-1} + ...
    r=len(c)-1
    K=max(K,r+6)
    w=[]; P=[[int(i==j) for j in range(n)] for i in range(n)]
    for k in range(K+1):
        w.append(sum(P[i][i] for i in range(n)))
        P=[[sum(P[i][t]*A[t][j] for t in range(n) if A[t][j]) for j in range(n)] for i in range(n)]
    # sprawdz rekurencje na wyrazach
    ok=all(sum(c[i]*w[k+r-i] for i in range(r+1))==0 for k in range(K+1-r))
    fac=' * '.join(f"({f})^{e}" if e>1 else f"({f})" for f,e in fl)
    print(f"== {name}  n={n}  st.={sorted(set(sum(r) for r in A))}")
    print(f"   w_k (k=0..8) = {w[:9]}")
    print(f"   wiel. char. = {fac}")
    print(f"   rekurencja rzedu {r}: {mp.as_expr()}   sprawdzona na {K+1-r} kolejnych wyrazach: {ok}")
    return w,r,fl

out=[]
cases=[("R(3,3)>5  C5", circ(5,{1}))]
for f,lab in [("r34_8.g6","R(3,4)>8"),("r35_13.g6","R(3,5)>13"),("r44_17.g6","R(4,4)>17"),("r36_17.g6","R(3,6)>17")]:
    L=[l for l in open('data/'+f) if l.strip()]
    for i,l in enumerate(L): cases.append((f"{lab} #{i+1}/{len(L)}",g6(l)))
cases.append(("R(5,5)>41 cyrk.",circ(41,{2,3,4,6,7,9,10,11,15,16})))
cases.append(("R(5,5)>42 Exoo",exoo()))
for name,A in cases:
    analiza(name+"  CZERWONY",A)
    analiza(name+"  NIEBIESKI",compl(A))

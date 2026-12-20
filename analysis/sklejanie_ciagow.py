# Sklejanie grafow = dzialania na ciagach w_k = tr(A^k). Wszystko na liczbach calkowitych.
from math import comb
from sympy import Matrix, symbols, factor_list
x=symbols('x'); K=10

def circ(n,S): return [[1 if i!=j and ((j-i)%n in S or (i-j)%n in S) else 0 for j in range(n)] for i in range(n)]
def walks(A,K=K):
    n=len(A); P=[[int(i==j) for j in range(n)] for i in range(n)]; w=[]
    for k in range(K):
        w.append(sum(P[i][i] for i in range(n)))
        P=[[sum(P[i][t] for t in range(n) if A[t][j]) for j in range(n)] for i in range(n)]
    return w
def order(A):
    return sum(degree for degree in [f.as_poly(x).degree() for f,e in factor_list(Matrix(A).charpoly(x).as_expr())[1]])
def compl(A): n=len(A); return [[0 if i==j else 1-A[i][j] for j in range(n)] for i in range(n)]
def union(A,B):
    n,m=len(A),len(B); return [[A[i][j] if i<n and j<n else (B[i-n][j-n] if i>=n and j>=n else 0) for j in range(n+m)] for i in range(n+m)]
def tensor(A,B):
    n,m=len(A),len(B); return [[A[i//m][j//m]*B[i%m][j%m] for j in range(n*m)] for i in range(n*m)]
def cart(A,B):
    n,m=len(A),len(B); return [[ (A[i//m][j//m] if i%m==j%m else 0)+(B[i%m][j%m] if i//m==j//m else 0) for j in range(n*m)] for i in range(n*m)]
def lex(A,B):  # G[H]: kazdy wierzcholek G zastapiony kopia H
    n,m=len(A),len(B); return [[ A[i//m][j//m] if i//m!=j//m else B[i%m][j%m] for j in range(n*m)] for i in range(n*m)]
def clique(A):
    n=len(A); N=[sum(1<<j for j in range(n) if A[i][j]) for i in range(n)]; best=[0]
    def rec(P,s):
        if s+bin(P).count('1')<=best[0]: return
        if P==0: best[0]=max(best[0],s); return
        while P:
            if s+bin(P).count('1')<=best[0]: return
            v=P.bit_length()-1; P&=~(1<<v); rec(P&N[v],s+1)
    rec((1<<n)-1,0); return best[0]

# --- czyste wzory na ciagach (bez patrzenia na graf) ---
f_union = lambda a,b,**k: [a[i]+b[i] for i in range(K)]
f_tensor= lambda a,b,**k: [a[i]*b[i] for i in range(K)]
f_cart  = lambda a,b,**k: [sum(comb(i,j)*a[j]*b[i-j] for j in range(i+1)) for i in range(K)]
def f_lex(a,b,n,m,e,**k):  # H regularny stopnia e; G[H] ma wart. wlasne m*lam+e oraz nietrywialne mu z krotnoscia n
    return [sum(comb(i,j)*m**j*e**(i-j)*a[j] for j in range(i+1)) + n*(b[i]-e**i) for i in range(K)]
def f_compl(a,n,d):
    return [(n-1-d)**i-(-1-d)**i+(-1)**i*sum(comb(i,j)*a[j] for j in range(i+1)) for i in range(K)]

G={'C5':circ(5,{1}),'C13':circ(13,{1,5}),'P17':circ(17,{1,2,4,8})}
print("Wzory na ciagach vs liczenie na grafie (K=%d wyrazow):"%K)
a=walks(G['C5']); print(" dopelnienie C5:", f_compl(a,5,2)==walks(compl(G['C5'])))
a=walks(G['C13']); print(" dopelnienie C13:", f_compl(a,13,4)==walks(compl(G['C13'])))
print()
print(f"{'sklejenie':<14}{'n':>4}{'omega':>7}{'alfa':>6}{'rzad':>6}  wzor==graf  daje")
for g,h in [('C5','C5'),('C5','C13'),('C13','C5'),('C5','P17')]:
    A,B=G[g],G[h]; a,b=walks(A),walks(B); n,m=len(A),len(B); e=sum(B[0])
    for nm,op,f in [('suma',union,f_union),('tensor',tensor,f_tensor),('kartez.',cart,f_cart),('leks. G[H]',lex,f_lex)]:
        C=op(A,B)
        if len(C)>40 and nm!='leks. G[H]': continue
        w=walks(C); ok=f(a,b,n=n,m=m,e=e)==w
        om,al=clique(C),clique(compl(C))
        r=order(C) if len(C)<=65 else '-'
        print(f"{g+' '+nm+' '+h:<22}{len(C):>4}{om:>7}{al:>6}{str(r):>6}  {ok}   R({om+1},{al+1})>{len(C)}")
print()
print("rzedy skladnikow:", {k:order(v) for k,v in G.items()}, " omega/alfa:", {k:(clique(v),clique(compl(v))) for k,v in G.items()})

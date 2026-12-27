# „Zegar z dwoma rodzajami wierzchołków”: wierzchołek i ma etykietę x_i ∈ {0,1}.
# Kolor krawędzi ij = A[d] gdy x_i = x_j, B[d] gdy x_i ≠ x_j (d = odległość na okręgu). Wady zegara nie są losowe, tylko zależą od etykiet.
import sys, itertools
n=int(sys.argv[1]); h=n//2
A=lambda d:d; B=lambda d:h+d; X=lambda i:2*h+1+i
c=2*h+n; E={}
cl=[[A(1)],[-X(0)]]
for i,j in itertools.combinations(range(n),2):
    c+=1; e=c; E[(i,j)]=e; d=min(j-i,n-j+i)
    c+=1; q=c   # q ⇔ (x_i == x_j)
    xi,xj=X(i),X(j)
    cl+=[[-q,-xi,xj],[-q,xi,-xj],[q,xi,xj],[q,-xi,-xj]]
    a,b=A(d),B(d)
    cl+=[[-q,-a,e],[-q,a,-e],[q,-b,e],[q,b,-e]]
for Q in itertools.combinations(range(n),5):
    vs=[E[p] for p in itertools.combinations(Q,2)]
    cl.append([-v for v in vs]); cl.append(vs)
with open(sys.argv[2],'w') as f:
    f.write(f'p cnf {c} {len(cl)}\n'); f.write(''.join(' '.join(map(str,x))+' 0\n' for x in cl))

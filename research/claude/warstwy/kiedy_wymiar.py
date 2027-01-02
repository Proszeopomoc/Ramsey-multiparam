"""Claude, 2.01.2027 (M. Machura: nowy wymiar nie moze pojawic sie za wczesnie ani za pozno). Warunek: wiersze tabeli to wektory CALKOWITE, a kazdy wiersz dodaje najwyzej jedna nowa wspolrzedna
(tak jest dla 1..4: nowe wielkosci 1,1,1,2^2). Ktore R(5,5) i ktore harmonogramy rzedu pasuja do znanych granic az do (N,N)? CP-SAT."""
import sys,itertools
from ortools.sat.python import cp_model
G={tuple(map(int,l.split()[:2])):tuple(map(int,l.split()[2:4])) for l in open('../schemat/granice.txt')}
def gr(a,b):
    a,b=min(a,b),max(a,b)
    if a==1:return (1,1)
    if a==2:return (b,b)
    return G.get((a,b),(2*a+b,10**7))
def rozw(N,x55,harm,lim=40,calk=True):
    """harm[n]=1 jesli wiersz n>=5 dodaje wspolrzedna"""
    m=cp_model.CpModel();U={1:[1],2:[1,1],3:[1,2,1],4:[1,3,2,2]};dim=4;R={}
    for n in range(5,N+1):
        w=[m.NewConstant(1),m.NewConstant(n-1)]+[m.NewIntVar(-300,300,f'u{n}_{i}') for i in range(2,dim)]
        if harm[n]: w.append(m.NewIntVar(1,300,f'n{n}'));dim+=1
        U[n]=w
    for s in range(1,N+1):
        for t in range(s,N+1):
            lo,hi=gr(s,t)
            if (s,t)==(5,5): lo=hi=x55
            v=m.NewIntVar(lo,hi,f'R{s}_{t}');R[s,t]=R[t,s]=v;cz=[]
            for a,b in zip(U[s],U[t]):
                if isinstance(a,int) or isinstance(b,int): cz.append(a*b)
                else:
                    p=m.NewIntVar(-90000,90000,'');m.AddMultiplicationEquality(p,[a,b]);cz.append(p)
            m.Add(sum(cz)==v)
    for s in range(3,N+1):
        for t in range(s,N+1):
            L,T=R[s-1,t],R[s,t-1];m.Add(R[s,t]<=L+T);m.Add(R[s,t]>=T+2*s-3);m.Add(R[s,t]>=L+2*t-3)
            a=m.NewIntVar(0,10**7,'');b=m.NewIntVar(0,10**7,'');pa=m.NewBoolVar('');pb=m.NewBoolVar('');m.Add(L==2*a+pa);m.Add(T==2*b+pb);m.Add(R[s,t]<=L+T-1).OnlyEnforceIf([pa.Not(),pb.Not()])
    S=cp_model.CpSolver();S.parameters.max_time_in_seconds=lim;S.parameters.num_workers=2;st=S.Solve(m)
    return S.StatusName(st),({k:S.Value(v) for k,v in R.items()} if st in(2,4) else None)
if __name__=='__main__':
    for x in (43,44,45,46):
        d=x-43
        if d not in (0,1): print(f'R(5,5)={x}: nowa wielkosc {d} nie jest kwadratem -> WYKLUCZONE przez warunek');continue
        for N in (6,7,8):
            for h in itertools.product((0,1),repeat=N-5):
                harm={5:d,**{6+i:b for i,b in enumerate(h)}};r,T=rozw(N,x,harm)
                print(f'R(5,5)={x} do ({N},{N}), nowe wymiary przy 5..{N}: {d}{"".join(map(str,h))}:',r,'' if T is None else f'np. R46={T[4,6]} R56={T[5,6]} R66={T[6,6]}'+(f' R47={T[4,7]} R57={T[5,7]} R77={T[7,7]}' if N>6 else ''),flush=True)

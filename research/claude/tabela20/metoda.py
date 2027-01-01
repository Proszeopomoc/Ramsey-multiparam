#!/usr/bin/env python3
"""Claude, 1.01.2027 (pomysl M. Machury): tabela 'metoda' M(s,t) = lewe + gorne - [oba parzyste], M(2,t)=t, do 20x20."""
def tabela(N=20,par=True):
    M={}
    for s in range(1,N+1):
        for t in range(1,N+1):
            if min(s,t)==1: M[s,t]=1
            elif min(s,t)==2: M[s,t]=max(s,t)
            else:
                a,b=M[s-1,t],M[s,t-1]; M[s,t]=a+b-(1 if par and a%2==0 and b%2==0 else 0)
    return M
if __name__=='__main__':
    M=tabela(); P=tabela(par=False)
    print('s\\t'+''.join(f'{t:>7}' for t in range(2,11)))
    for s in range(2,11): print(f'{s:>3}'+''.join(f'{M[s,t]:>7}' if t>=s else '      .' for t in range(2,11)))
    print('przekatna s: dwumian, metoda, strata, strata/dwumian')
    for s in range(3,21): print(s,P[s,s],M[s,s],P[s,s]-M[s,s],f'{(P[s,s]-M[s,s])/P[s,s]:.4f}')
    print('pola z kara (oba sasiedzi parzyste), wiersz = s, kolumny t=3..20')
    for s in range(3,21): print(f'{s:>3} '+''.join('#' if M[s-1,t]%2==0 and M[s,t-1]%2==0 else '.' for t in range(3,21)))
    print('liczba pol z kara',sum(M[s-1,t]%2==0 and M[s,t-1]%2==0 for s in range(3,21) for t in range(3,21)),'z',18*18)

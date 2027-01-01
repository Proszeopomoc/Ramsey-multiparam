"""Przykłady liczbowe do testu rzędu i nierówności, bez dodatkowych pakietów."""
from fractions import Fraction
# Tabele Ia i Ib, DS1.18
lo=[[6,9,14,18,23,28,36,40],[18,25,36,49,59,73,92],[43,59,80,101,133,149],[102,115,134,183,204],[205,219,252,292],[282,329,343],[565,581],[798]]
hi=[[6,9,14,18,23,28,36,41],[18,25,40,58,79,105,135],[46,85,133,193,282,381],[160,270,423,651,944],[492,832,1368,2119],[1518,2662,4402],[4956,8675],[16064]]
P=[[1,0,0,0],[1,1,0,0],[1,2,1,0],[1,3,2,2],[1,4,5,1],
   [1,5,7,5],[1,6,10,7],[1,7,13,8],[1,8,19,11],[1,9,21,15]]
tail={43:(1,[0,2,5,0,5,8]),44:(1,[1,2,5,0,5,8]),
      45:(2,[1,1,4,0,3,5]),46:(3,[1,1,3,0,3,5])}

def rank(M):
    A=[list(map(Fraction,row)) for row in M]
    pos=0
    for j in range(len(A[0])):
        pivot=next((k for k in range(pos,len(A)) if A[k][j]),None)
        if pivot is None:continue
        A[pos],A[pivot]=A[pivot],A[pos]
        for k in range(pos+1,len(A)):
            c=A[k][j]/A[pos][j]
            A[k]=[x-c*y for x,y in zip(A[k],A[pos])]
        pos+=1
    return pos

def verify(M):
    for i in range(10):
        for j in range(10):
            a,b=sorted((i,j))
            v=M[i][j]
            assert M[j][i]==v
            if a<2: assert v==(1 if a==0 else b+1)
            else: assert lo[a-2][b-a]<=v<=hi[a-2][b-a]
            if i>=1 and j>=1:
                up,left=M[i-1][j],M[i][j-1]
                assert v<=up+left-int(up%2==left%2==0)
                assert v>left
                if j>=2: assert v-left>=2*i-1
    return [rank([row[:k] for row in M[:k]]) for k in range(1,11)]

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Uruchom bez -O")
    for x,(d,z) in tail.items():
        u=[0]*4+z
        T=[[sum(a*b for a,b in zip(s,t))+d*u[i]*u[j] for j,t in enumerate(P)] for i,s in enumerate(P)]
        ranks=verify(T)
        assert T[4][4]==x and ranks[-1]==5
        print("x =",x,"rzędy",ranks)
        for row in T:print(*row)

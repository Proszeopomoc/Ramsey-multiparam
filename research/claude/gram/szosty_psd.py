from fractions import Fraction as F
def psd(M): # dokladnie, LDL na ulamkach
    M=[[F(x) for x in r] for r in M]; n=len(M)
    for i in range(n):
        d=M[i][i]
        if d<0: return False
        if d==0:
            if any(M[i][j] for j in range(i,n)): return False
            continue
        for r in range(i+1,n):
            f=M[r][i]/d
            if f: M[r]=[a-f*b for a,b in zip(M[r],M[i])]
    return True

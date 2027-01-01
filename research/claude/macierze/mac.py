import itertools, gzip, numpy as np
D='/home/claude/ramsey-multiparam/data/'
def g6(l):
    l=l.strip(); n=ord(l[0])-63; b=[(ord(c)-63>>(5-k))&1 for c in l[1:] for k in range(6)]
    M=np.zeros((n,n),int); t=0
    for j in range(1,n):
        for i in range(j): M[i,j]=M[j,i]=b[t]; t+=1
    return M
def kl(M,c,k):
    n=len(M); A=[sum(1<<j for j in range(n) if j!=i and M[i,j]==c) for i in range(n)]
    def e(X,k):
        if k==0: return True
        while X:
            i=(X&-X).bit_length()-1; X&=X-1
            if e(X&A[i],k-1): return True
        return False
    return e((1<<n)-1,k)
def dobra(M,s,t): return not kl(M,1,s) and not kl(M,0,t)
def cyrk(M):   # dla każdego modułu: odsetek par zgodnych z większością swojej przekątnej |i-j| mod m
    n=len(M); o=[]
    for m in (n,n+1,10**6):
        d={}
        for i in range(n):
            for j in range(i): k=i-j; k=min(k,m-k); d.setdefault(k,[0,0])[M[i,j]]+=1
        o.append(round(sum(max(v) for v in d.values())/(n*(n-1)/2),3))
    return o

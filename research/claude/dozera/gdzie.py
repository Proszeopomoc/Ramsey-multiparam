import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from granica_gpt import *
def arg(a,b,n,k):
    lo,hi=max(0,n-r(a+1,b)),min(n-1,r(a,b+1)-1); v=[(sum(f(a-1,b,d,j)*f(a,b-1,n-1-d,k-1-j) for j in range(k))*n//k,d) for d in range(lo,hi+1)]; return max(v)
print('poziom (4,4) host (5,5,42): k, granica, najgorszy stopien d, granica dla d=21')
for k in range(4,18):
    m,d=arg(4,4,42,k); s=sum(f(3,4,21,j)*f(4,3,20,k-1-j) for j in range(k))*42//k; print(k,f(4,4,42,k),d,s,round(m/comb(42,k),3))
for n in (17,20,21,24): print('host (4,5) n=',n,[ (k,arg(3,4,n,k)[1]) for k in range(1,9)],[f(3,4,n,k) for k in range(9)])
g={m:min(sum(bin(x).count('1') for x in a)//2 for a in rodz(5,m)) for m in range(14)}; print('min krawedzi (3,5,m):',g)

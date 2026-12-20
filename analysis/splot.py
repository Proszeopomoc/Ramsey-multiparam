# Convolution and reflection in circulant colourings.
# For a circulant on Z_n with connection set S, the number of common red neighbours
# of two vertices at distance d is  |S ∩ (S+d)| = (1_S * 1_S~)(d), the AUTOCORRELATION
# of S — literally a convolution.  Reflection: S must satisfy S = -S.
import numpy as np
n=41; S={2,3,4,6,7,9,10,11,15,16}
S=S|{n-s for s in S}                       # the reflection S = -S
ind=np.zeros(n); ind[list(S)]=1
auto=np.array([int(sum(ind[(d+s)%n] for s in S)) for d in range(n)])
out=[]
def say(x): print(x,flush=True); out.append(x)
say(f"our 41-point circulant: |S| = {len(S)} (20-regular), S = -S (reflection symmetric)")
say(f"autocorrelation a(d) = |S ∩ (S+d)| for d = 0..40:")
say("  "+" ".join(f"{v:2d}" for v in auto))
red=[auto[d] for d in range(1,n) if d in S]
blue=[auto[d] for d in range(1,n) if d not in S]
say(f"  on RED distances  (d in S):     {sorted(set(red))}  -> max {max(red)} (funnel allows 13)")
say(f"  on BLUE distances (d not in S): {sorted(set(blue))}  -> max {max(blue)}")
say("")
say("FOURIER: convolution becomes multiplication, so the autocorrelation's transform")
say("is |S^(k)|^2, and those are exactly the graph's eigenvalues shifted.")
F=np.fft.fft(ind); P=np.abs(F)**2
ev=np.sort(np.real(np.fft.fft(ind)))[::-1]
say(f"  |S^(k)|^2 takes {len(set(np.round(P,6)))} distinct values; min {P.min():.2f}, max {P.max():.2f}")
say(f"  graph eigenvalues = Re S^(k): min {ev.min():.3f}, max {ev.max():.3f}")
say("")
say("WHAT THIS BUYS")
say("  A circulant (5,5)-colouring IS a subset S of Z_n with S = -S whose autocorrelation")
say("  stays <= 13 on S and whose complement obeys the mirror condition.  That is a")
say("  classical object: a set with prescribed bounded autocorrelation, the same family")
say("  as difference sets and perfect difference families.")
say("  The Fourier side turns the convolution into multiplication, which is why the")
say("  spectral and the counting pictures are the same picture.")
say("")
say("  But the autocorrelation bound alone is NOT sufficient: it controls pairs, and")
say("  a K5 is a 5-point condition.  We checked the sufficient direction by brute force")
say("  (all 2^21 circulants at n=43) and found nothing, so no clever autocorrelation")
say("  criterion could have found a colouring there either - there is none to find.")
open('results/splot.txt','w').write("\n".join(out)+"\n")

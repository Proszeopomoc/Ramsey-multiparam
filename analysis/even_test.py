# Hypothesis test: "codegrees are even" (spread <= 0.18, the largest value seen in all
# 328 real (5,5,42) graphs), added to the third-order sieve. Grid over the mean.
import sys; sys.argv=['x']
from k4_55b import run
import numpy as np
for n in []:
    for col in ['R','B']:
        feas=[]
        for ma in np.arange(4.0,14.0,0.25):
            r=run(n,even=[(0.18**2,(ma,ma+0.25),col)])
            if r!='IMPOSSIBLE': feas.append((round(ma,2),r))
        print(n,col,'feasible mean windows:',feas[:6],'...' if len(feas)>6 else '', 'count',len(feas),flush=True)

import itertools
for n in [53,52,51]:
    wins=[w for w in np.arange(4.0,14.0,0.25) if run(n,even=[(0.18**2,(w,w+0.25),'R')])!='IMPOSSIBLE']
    both=[(a,b) for a in wins for b in wins if run(n,even=[(0.18**2,(a,a+0.25),'R'),(0.18**2,(b,b+0.25),'B')])!='IMPOSSIBLE']
    print(n,'joint red+blue evenness feasible windows:',[(float(a),float(b)) for a,b in both],flush=True)

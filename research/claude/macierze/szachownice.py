#!/usr/bin/env python3
"""Claude, 1.01.2027: szachownice: z lewej s x t pól, z prawej (R-1) x (R-1) pól (największy graf bez zakazanych klik)."""
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
CM=ListedColormap(['#f3ead7','#3b2f2a'])
D=[(3,3,5,'6'),(4,4,17,'18'),(5,5,42,'43–46'),(3,7,22,'23'),(4,5,24,'25')]
fig,ax=plt.subplots(5,2,figsize=(8,20),facecolor='white',gridspec_kw=dict(hspace=.24,wspace=.06,left=.03,right=.97,top=.945,bottom=.01))
def sz(a,r,c,box,tyt):
    a.imshow(np.add.outer(np.arange(r),np.arange(c))%2,cmap=CM,vmin=0,vmax=1,interpolation='nearest')
    a.add_patch(plt.Rectangle((-.5,-.5),c,r,fill=False,ec='#3b2f2a',lw=2,clip_on=False))
    m=box/2; a.set_xlim(c/2-.5-m,c/2-.5+m); a.set_ylim(r/2-.5+m,r/2-.5-m); a.axis('off'); a.set_title(tyt,fontsize=14,pad=8)
for k,(s,t,n,R) in enumerate(D):
    sz(ax[k,0],s,t,7,f'({s},{t}):  {s} × {t} = {s*t} pól'); sz(ax[k,1],n,n,n,f'R = {R}:  plansza {n} × {n}')
fig.suptitle('Szachownice dla (3,3), (4,4), (5,5), (3,7), (4,5)',fontsize=17,y=.982)
fig.savefig('5_szachownice.png',dpi=130)

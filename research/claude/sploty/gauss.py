# Niezależna kontrola: całka Gaussa (wzór analityczny dla par odcinków, Klenin–Langowski) dla wszystkich 36 par trójkątów.
import numpy as np, itertools
P=np.array([(-52, 255, -236), (-453, -717, -619), (774, 385, -987), (-308, 29, -51), (839, 238, -835), (-316, 135, 917), (262, 433, -917), (491, -224, -654)],float)
def seg_lk(p1,p2,p3,p4):
    r13,r14,r23,r24=p3-p1,p4-p1,p3-p2,p4-p2
    n=[np.cross(r13,r14),np.cross(r14,r24),np.cross(r24,r23),np.cross(r23,r13)]
    n=[v/np.linalg.norm(v) for v in n]
    om=sum(np.arcsin(np.clip(np.dot(n[i],n[(i+1)%4]),-1,1)) for i in range(4))
    return om*np.sign(np.dot(np.cross(p4-p3,p2-p1),r13))/(4*np.pi)
def lk(t1,t2):
    s=0
    for a,b in ((t1[0],t1[1]),(t1[1],t1[2]),(t1[2],t1[0])):
        for c,d in ((t2[0],t2[1]),(t2[1],t2[2]),(t2[2],t2[0])):
            s+=seg_lk(P[a],P[b],P[c],P[d])
    return s
A=[0,1,2];B=[3,4,5]
res=[(t1,t2,round(lk(t1,t2),3)) for a in A for b in B for a2 in A for b2 in B if a!=a2 and b!=b2 for t1,t2 in [((a,b,6),(a2,b2,7))]]
nz=[r for r in res if abs(r[2])>0.5]
print('par:',len(res),'niezerowy splot:',nz)

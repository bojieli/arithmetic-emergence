import numpy as np,glob
print('tag h dt halfwidth R P0 Emean Smean impulse flux P820 closureMax/E v400-560 v640-820 x820 shapeSlope shapeV shapeErrorRMS deltaP640-820 rawPredSlope ZcorrectedSlope v_cenFit intercept center_err')
def compute(path):
 a=np.load(path)['d']
 t=np.arange(len(a))*.5
 from scipy.integrate import cumulative_trapezoid
 for k,R in enumerate([80,120,160]):
    D,z,E,S,P,H,F,X,V,Y,M,N=a[:,k].T
    C=z/D
    def slope(l,r,C=C):
      sel=(t>=l)&(t<=r)
      return np.polyfit(t[sel],C[sel],1)[0]
    w=float(path[:-4].split("_")[3]); center=(260+w) if w>0 else 0
    target=(M*(t-center)+N)/D
    ok=t>=640
    v0,x0=np.linalg.lstsq(np.stack([target[ok],M[ok]/D[ok]],axis=1),C[ok],rcond=None)[0]
    op=lambda g:cumulative_trapezoid(g,t,initial=0)
    err=np.max(abs(P-P[0]-op(F-H)))/np.mean(E)
    print(path[:-4].replace('_',' '),R,*map(lambda x:'%.9g'%x,[P[0],E.mean(),S.mean(),op(F)[-1],op(H)[-1],P[-1],err,slope(400,560),slope(640,820),C[-1],slope(640,820,X),V[t>=640].mean(),np.sqrt((Y[t>=640]**2).mean()),P[-1]-P[t==640][0],slope(640,820,target),slope(640,820,(z-N)/M),v0,x0,np.sqrt(np.mean((C[ok]-target[ok])**2))]))
for path in sorted(glob.glob('*.npz')):compute(path)

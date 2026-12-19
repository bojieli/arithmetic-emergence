from modes import *
from scipy.linalg import eigvalsh
for r in [769,770,771]:
 ids,b=table(r)
 L,n=b.shape
 D=np.roll(np.eye(L),-1,axis=0)-np.eye(L)
 lo=min(eigvalsh(D.T@(v[:,None]*D),subset_by_index=(1,1))[0] for v in b.T)/.04**2
 print(r,'lowest spatial gap lower bound',lo,'target mu',mu)
# mass projection for finite wavelength in homogenized XY
_,b=table(771)
B=np.diag(1/(1/b).mean(0))
for R in [32,48,64,96,144,240]:
 W=stats(R)
 print('R',R,'mass weight',np.trace(V.T@W[0]@V),'speed launch species',np.sqrt(np.trace(B@W[0])/np.trace(W[0])))
W=stats(96)
for k in [0.01,.04,.08,.12,.18,.24,.30,.407/(np.sqrt(3)*c)]:
 lam,V1=np.linalg.eigh(M+k*k*B)
 wt=np.diag(V1.T@W[0]@V1)/np.trace(W[0])
 coeff=np.diag(V1.T@B@V1)
 # group v = k*coeff/omega. energy weighting by W assumes carrier envelope fixed
 omega=np.sqrt(lam)
 print('k',k,'rmsfreq',np.sqrt(wt@lam-(wt@omega)**2),'vgroup avg/c',k*wt@(coeff/omega)/c,'eff',np.sqrt(wt@coeff),'maxweight',max(wt),'fracPrimary14',wt[np.argsort(wt)[-14:]].sum())

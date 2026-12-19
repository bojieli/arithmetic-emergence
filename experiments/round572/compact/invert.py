import numpy as np,csv
from scipy.optimize import least_squares
from pathlib import Path
def load(path):
 q=[np.load(path/f'template{j}_0.npz') for j in range(15)]
 L,R=(np.array([x[k] for x in q]) for k in ['left','right'])
 X=np.stack([x['raw'][400:1081] for x in q],axis=3)
 y=np.array([x['net'][1] for x in q])
 return L,R,X,y
def feats(S,D):
 return np.array([np.ones_like(S.real),S.real,S.imag,abs(S)**2,abs(D)**2]),np.array([D.real,D.imag,(S*D.conjugate()).real,(S*D.conjugate()).imag])
def model(path):
 L,R,Q,y=load(path)
 F,G=feats((L+R)/2,(R-L)/2)
 print('ranks',np.linalg.matrix_rank(F),np.linalg.matrix_rank(G))
 return Q[:,:,1]@np.linalg.pinv(F),Q[:,:,0]@np.linalg.pinv(G),y@np.linalg.pinv(F)
def fit(obs,A,B,C,low,high,R,remove):
 def filter(x):
    t=np.arange(len(x));u=np.hanning(len(t))
    f=2*np.pi*np.fft.rfftfreq(len(t))
    out=np.fft.rfft(x*u.reshape((-1,)+(1,)*(x.ndim-1)),axis=0)/len(t)
    return out[(f>low)&(f<high)][:,R]
 a,b=filter(A),filter(B)
 s,d=filter(obs[:,:,1]),filter(obs[:,:,0])
 # Remove fixed quadrupole background and (optionally) project out residual coherent carrier.
 if remove:
    bg=a[...,0].reshape(-1)
    def orth(y):
        r=y.ravel()
        return r-bg*(np.vdot(bg,r)/np.vdot(bg,bg))
 else:orth=lambda y:y.ravel()
 def residual(x):
    S,D=complex(*x[:2]),complex(*x[2:])
    even,odd=feats(S,D)
    diff=np.r_[orth(a@even-s),(b@odd-d).ravel()]
    return np.r_[diff.real,diff.imag]*1e6
 res=least_squares(residual,np.zeros(4),max_nfev=64)
 S,D=complex(*res.x[:2]),complex(*res.x[2:])
 y=C@feats(S,D)[0]
 return S-D,S+D,y-C[0],y,np.linalg.norm(res.fun),np.linalg.svd(res.jac,compute_uv=False)[-1]
def modes():
 for lo,hi in [(.30,.52),(.68,.92),(.3,.95),(.12,1.6)]:
    for label,R in [('both',slice(None)),('inner',0),('outer',1)]:
        for subtract in [False,True]:
            yield f'{label}_{lo}_{hi}_{int(subtract)}',(lo,hi,R,subtract)
if __name__=='__main__':
 M=model(Path('../projection'))
 x=np.load('blind.npz')['raw']
 with open('forecast.csv','x') as f:
    c=csv.writer(f);c.writerow('mode case L R bias rate norm smin'.split())
    for mode,args in modes():
        for k in range(5):
            c.writerow([mode,k,*fit(x[...,k],*M,*args)])

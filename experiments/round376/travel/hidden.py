exec(open('scan.py').read().split('for kind in')[0])
from collections import Counter
pairs=(f+np.roll(f,-1,axis=1))%5
assert np.all((np.sort(pairs)==x).all(axis=1)==aff)
print('edge sums',np.sum((np.sort(pairs)==x).all(axis=1)))
# All phases and permutations of the diagonal, five-cycle hopping
rng=np.random.default_rng(376)
for law in ['regular','regular7','third','third7','lopsided','random']:
 gaps=[];spread=[];small=[];err=[]
 for p in np.r_[np.linspace(.001,np.pi/5,31),rng.uniform(-np.pi/5,np.pi/5,12)]:
  z=B(p,int(law.endswith('7')))
  if law.startswith('regular'):h,g=z,B(2*p,int(law.endswith('7')))
  elif law.startswith('third'):h,g=z*abs(z)**2,np.conj(z)**3
  elif law=='lopsided':h,g=z,.95*np.conj(z)**3
  else:h,g=rng.normal(size=2)+1j*rng.normal(size=2)
  h,g=-h/2,-g/2
  T=h*U+g*U@U;T=T+T.conj().T
  D=a-2;E=np.linalg.eigvalsh(D[...,None]*np.eye(5)+T)
  C=np.sum(D*np.roll(D,1,axis=2),axis=2)
  tr4=(E**4).sum(axis=-1)
  tr5=(E**5).sum(axis=-1)
  A=abs(h)**2-abs(g)**2
  R=(h*h*g.conjugate()-h*g*g).real
  d4=tr4-4*A*C
  C3=np.sum(D**2*(np.roll(D,1,axis=2)+np.roll(D,-1,axis=2)),axis=2)
  d5=tr5-10*R*C-5*A*C3
  err.append(max(np.ptp(d4,axis=1).max(),np.ptp(d5,axis=1).max()))
  gaps.append(np.ptp(E,axis=1).max())
  spread.append(np.ptp(E[~aff],axis=1).max(axis=1).min())
  small.append(np.linalg.eigvalsh(T+np.eye(5)*2).min())
 print(law,'max split',max(gaps),'largest min split',max(spread),'max moment residual',max(err),'east min',min(small))
 if law.startswith('third'):assert max(gaps)<1e-12
 assert max(err)<1e-8

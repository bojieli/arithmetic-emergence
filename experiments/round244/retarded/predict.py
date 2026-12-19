from clock import *
def profile(d,v):
 T=20*d
 c=np.array(v).reshape(-1,6,T-2)
 n=520*d
 x,y=np.mgrid[:5,:5]
 a=np.array([np.cos(2*np.pi*(i*x)/5)*np.cos(2*np.pi*(j*y)/5) for i,j in xy])
 k=2*np.pi*np.arange(T-2)/n
 K=K0/d**2
 l=K*(2-2*np.cos(k))+(1+K0-K)*(2-2*np.cos(5*k))
 L=l[None,:]+K*np.array([4-2*np.cos(2*np.pi*i/5)-2*np.cos(2*np.pi*j/5) for i,j in xy])[:,None]
 r=c[0];z=r-c[1]/T if len(c)>1 else r
 p=[]
 for t in range(T):
  p.append(.032*(1-L/C)*r)
  r,z=2*r-z+.04*(A[t%4]-L)*r,r
 return np.array(p),a,l
def predict(d,v):
 psi,l,th=setup(d)
 p,a,m=profile(d,v)
 K=K0/d**2
 data={'proxy':float(-2*np.average(p[:,0,:].sum(axis=1),weights=np.tile(E,5*d)))}
 for i in range(2):
  x,y=np.mgrid[:5,:5]
  rot=np.exp(2j*np.pi*(i+1)*x/5)
  density=0.
  for axis in (1,2):
   f=K*np.abs(psi[i]-np.roll(psi[i],-1,axis)*(rot if axis==2 else 1.))**2
   density=density+f+np.roll(f,1,axis)
  energy=np.einsum('jxy,bxy->jb',density,a)
  lam=energy[0,0]/2
  assert np.max(abs(energy.mean(axis=0)-np.r_[2*lam,np.zeros(5)]))<1.e-14
  B=np.einsum('jb,tbm->tjm',energy,p)
  B=np.concatenate([B,(2*lam*p[:,0,:])[:,None,:]],axis=1)
  def solve(axial):
   q=1.;z=l[i];u=w=np.zeros_like(B[0],complex)
   for t,b in enumerate(B):
    u,w=2*u-w+.04*((A[t%4]-lam-axial)*u+q*b),u
    q,z=2*q-z+.04*(A[t%4]-lam)*q,q
   return -2*((w-l[i].conj()*u).sum(axis=1)/(z-l[i].conj()*q)).imag/(5*d*th[i])
  r=solve(m);h=solve(0.)
  assert abs(r[:-1].mean()-r[-1])<1.e-12
  data[i+1]=dict(full=r[:-1].tolist(),mean=float(r[-1]),local=float(h[-1]))
 return data
if __name__=='__main__':
 old=json.loads(Path('launches.json').read_text())
 new={};out={}
 for d in (1,2,3):
  rng=np.random.default_rng(244+d)
  new[d]={}
  for j,name in enumerate(('rest','moving')):
   v=rng.normal(size=(1+j,6,20*d-2))*np.exp(-np.arange(20*d-2)/4)
   v=v*(.003/np.sum(abs(v)))
   new[d][name]=[dict(coeff=v.flatten().tolist())]
   for tag,q in [('old',old[str(d)]),('new',new[d])]:
    out[f'{tag}/{d}/{name}']=predict(d,q[name][-1]['coeff'])
 Path('new.json').write_text(json.dumps(new,indent=1))
 Path('forecast.json').write_text(json.dumps(out,indent=1))

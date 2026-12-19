def incident(t,r,width,center,null=False):
 c=np.sqrt(.95/4)
 lo=np.maximum(-1,(t-r/c-center)/width)
 hi=np.minimum(1,(t+r/c-center)/width)
 ix=lo<hi
 x,w=np.polynomial.legendre.leggauss(10)
 u=(lo[ix,None]*(1-x)+hi[ix,None]*(1+x))/2
 v=np.zeros_like(t)
 v[ix]=width**2*(hi[ix]-lo[ix])*c/(4*r)*(((1-u*u)**6*(.47915742374995507*(1-15*u*u) if null else 1))@w)/(12/np.sqrt(11)*(10/11)**5)
 return v

from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
T=np.arange(35961)*.5+1204
knots=np.arange(0,19651,150)
def read(a,rows,site,h,i):
 u=a[:,i];row=rows[i]
 q=u[:,5:9:2]+1j*u[:,6:9:2]
 v=u[:,9:13:2]+1j*u[:,10:13:2]
 r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
 z=(q-1j*v/mass)[8:-8] if site=='core' else r[8:-8]-1j*velocity(r)/mass
 p=np.unwrap(np.angle(z),axis=0)
 t=4+1200*(p-p[0])/[480.413,416.719]
 j=np.arange(2400,len(t)-24)
 s=np.vstack((np.zeros(2),np.cumsum(t,axis=0)))
 x=(s[j+13]-s[j-12])/25
 assert x.min()>0 and x.max()<knots[-1]
 tau=T+[0,.02,-.02,.02,-.02][i]*incident(T,h if site=='core' else 10.,576,12000,i>2)
 ok=row['pre']<1e-8 and row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
 return x,tau,bool(ok and np.diff(x,axis=0).min()>0)
def age(x,c):
 return x+np.column_stack([np.interp(y,knots,z) for y,z in zip(x.T,c)])
from scipy.optimize import linprog
from scipy.sparse import diags,block_diag,csr_matrix,hstack,vstack
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 h=float(name.split('_')[1]);out=[]
 for site in ['core','sensor']:
  data=[read(a,rows,site,h,i) for i in range(3)]
  assert all(d[-1] for d in data)
  n=len(knots)
  D=diags([-1.,1.],[0,1],shape=(n-1,n))
  D=block_diag([D,D])
  D=hstack([D,csr_matrix((D.shape[0],1))])
  A=vstack([D,-D]);b=np.full(A.shape[0],3.)
  c=np.zeros((2,n));E=0;lag=1200
  from scipy.sparse import eye
  K=diags([1.,-2.,1.],[0,1,2],shape=(n-2,n))
  K=block_diag([K,K]);m=K.shape[0]
  K=hstack([K,csr_matrix((m,1))])
  penalty=vstack([hstack([K,-eye(m)]),hstack([-K,-eye(m)])])
  for step in range(180):
   add=[];maxerr=0
   for x,t,ok in data:
    X,Y=age(x,c).T
    for mode,e in enumerate([X-t,Y-t,X-Y]):
     for sign in [1,-1]:
      f=sign*e-E*1e-6*t
      g=f[lag:]-np.minimum.accumulate(f[:-lag])
      maxerr=max(maxerr,float(g.max()))
      for start in range(0,len(g),600):
       j=start+int(g[start:start+600].argmax())+lag
       if g[j-lag]<2e-6:continue
       i=int(f[:j-lag+1].argmin())
       dt=t[j]-t[i]
       wt=np.array([[1,0],[0,1],[1,-1]][mode])*sign*1e6/dt
       row=np.zeros(2*n+2)
       for l,direction in [(i,-1),(j,1)]:
        for k in range(2):
         u=x[l,k]/150;idx=int(u);r=u-idx
         row[n*k+idx]+=direction*wt[k]*(1-r)
         row[n*k+idx+1]+=direction*wt[k]*r
       row[-2]=-1
       row[-1]=-wt@(x[j]-x[i]-dt)
       add.append(row)
   if not add:break
   mat=np.array(add)
   A=vstack([A,csr_matrix(mat[:,:-1])]);b=np.r_[b,mat[:,-1]]
   reg=vstack([hstack([A,csr_matrix((len(b),m))]),penalty])
   res=linprog(np.r_[np.zeros(2*n),1,np.full(m,.3)],A_ub=reg,b_ub=np.r_[b,np.zeros(2*m)],bounds=[(-60,60)]*(2*n)+[(0,None)]*(1+m),method='highs')
   assert res.success,res.message
   E=float(res.x[2*n]);c=res.x[:2*n].reshape(2,n)
   print(site,step,E,maxerr,len(b),file=sys.stderr,flush=True)
  else:raise AssertionError('iterations')
  out.append(dict(site=site,E=E,max=E+maxerr*1e6/580,steps=step,c=c.tolist()))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

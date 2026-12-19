from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 u=a[:,4]
 row=json.loads(Path(name).read_text())['rows'][4]
 assert row['lam']==1
 q=u[:,5:9:2]+1j*u[:,6:9:2]
 v=u[:,9:13:2]+1j*u[:,10:13:2]
 r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
 out=[]
 for site,z in [('core',(q-1j*v/mass)[8:-8]),('sensor',r[8:-8]-1j*velocity(r)/mass)]:
  p=np.unwrap(np.angle(z),axis=0)
  delta=p[4800:]-p[2400:-2400]
  assert delta.min()>0
  valid=row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  t=4+1200*(p-p[0])/[480.413,416.719]
  from scipy.optimize import linprog
  for degree in range(1,5):
   basis=np.stack([4800*((t-4800)/4800)**k for k in range(1,degree+1)],axis=2)
   F=(basis[4800:]-basis[2400:-2400])/1200
   A,B=F[:,0],F[:,1]
   Z=np.zeros_like(A)
   X=np.block([[A,Z],[Z,B],[A,-B]])
   Y=np.repeat([1e6,1e6,0.],len(A))
   n=degree*2
   offset=np.zeros(n);offset[::degree]=1e6
   y=Y-X@offset
   M=np.vstack([X,-X])
   res=linprog(np.r_[np.zeros(n),1.],A_ub=np.column_stack([M,-np.ones(len(M))]),b_ub=np.r_[y,-y],bounds=(None,None),method='highs')
   assert res.success
   coeff=offset+res.x[:n]
   upper=float(abs(X@coeff-Y).max())
   w=res.ineqlin.marginals.reshape(2,-1)
   w=w[0]-w[1]
   ix=np.round(np.linspace(0,len(A)-1,degree)).astype(int)
   ind=np.r_[ix,ix+len(A)]
   w[ind]-=np.linalg.solve(X[ind].T,w@X)
   support=np.flatnonzero(w)
   lower=float(abs(w@Y)/abs(w).sum())
   assert abs(w@X).max()<1e-10 and abs(upper-lower)<1e-3
   age=(basis*coeff.reshape(2,degree)).sum(2)*1e-6
   forward=bool(np.diff(age,axis=0).min()>0)
   cert=[[int(i),float(w[i]),float(Y[i]),X[i].tolist()] for i in support]
   out.append(dict(site=site,valid=valid,degree=degree,lower=lower,upper=upper,forward=forward,coeff=coeff.tolist(),cert=cert))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

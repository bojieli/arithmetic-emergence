periods={'core': [[1130, 874, 580, 1409], [874, 1140, 708, 590]], 'sensor': [[1130, 1425, 1900, 570], [1130, 880, 588, 1900]]}
from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 u=a[:,2]
 row=json.loads(Path(name).read_text())['rows'][2]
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
  T=np.arange(len(p)-2400)*.5
  lag=1200
  for degree in (5,7,9,11):
   angle=2*np.pi*t[:,:,None]/np.array(periods[site])[None,:,:]
   basis=np.stack([9600*((t-9600)/9600)**k for k in range(1,4)]+[9600*fn(angle[:,:,j]) for j in range(4) for fn in (np.sin,np.cos)],axis=2)[:,:,:degree]
   n=degree*2
   offset=np.zeros(n);offset[::degree]=1e6
   ends=np.rint(np.linspace(0,len(T)-1-lag,31)).astype(int)
   pairs=[(int(i),int(i)+lag) for i in ends]
   for iteration in range(480):
    I,J=np.array(pairs).T
    F=(basis[J+2400]-basis[I+2400])/(T[J]-T[I])[:,None,None]
    A,B=F[:,0],F[:,1]
    Z=np.zeros_like(A)
    X=np.block([[A,Z],[Z,B],[A,-B]])
    Y=np.repeat([1e6,1e6,0.],len(A))
    y=Y-X@offset
    M=np.vstack([X,-X])
    res=linprog(np.r_[np.zeros(n),1.],A_ub=np.column_stack([M,-np.ones(len(M))]),b_ub=np.r_[y,-y],bounds=(None,None),method='highs',options={'threads':1})
    assert res.success,res.message
    coeff=offset+res.x[:n]
    E=float(abs(X@coeff-Y).max())
    age=(basis*coeff.reshape(2,degree)).sum(2)
    a1,a2=age[2400:].T
    excess=0.;new=set()
    for error in (a1-1e6*T,a2-1e6*T,a1-a2):
     for sign in (1,-1):
      f=sign*error-E*T
      g=f[lag:]-np.minimum.accumulate(f[:-lag])
      j=int(g.argmax())+lag
      excess=max(excess,float(g[j-lag]))
      for start in range(0,len(g),1800):
       j=start+int(g[start:start+1800].argmax())+lag
       if g[j-lag]<=.002:continue
       i=int(f[:j-lag+1].argmin())
       new.add((i,j))
    if not new:break
    assert new.isdisjoint(pairs)
    pairs.extend(sorted(new))
   else:raise AssertionError('no convergence')
   upper=E+excess/600+1e-7
   w=res.ineqlin.marginals.reshape(2,-1)
   w=w[0]-w[1]
   ix=np.rint(np.linspace(0,29,degree)).astype(int)
   ind=np.r_[ix,ix+len(A)]
   w[ind]-=np.linalg.solve(X[ind].T,w@X)
   support=np.union1d(ind,np.flatnonzero(w))
   lower=float(abs(w@Y)/abs(w).sum())
   assert abs(w@X).max()<1e-10 and abs(upper-lower)<1e-3
   forward=bool(np.diff(age,axis=0).min()>0)
   cert=[[int(i//len(A)),pairs[i%len(A)],float(w[i]),float(Y[i]),X[i].tolist(),bool(i in ind)] for i in support]
   out.append(dict(site=site,valid=valid,degree=degree,lower=lower,upper=upper,forward=forward,coeff=coeff.tolist(),iterations=iteration+1,cert=cert))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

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
  for scale in (0.,.5,1.):
   age=t+scale*np.array([1.23,-1.39])*5e-8*((t-5200)**2-(4-5200)**2)
   assert np.diff(age,axis=0).min()>0
   first,b=((age[4800:]-age[2400:-2400])/1200).T
   ratio=first/b
   bound=1e6*(1-np.sqrt(ratio.min()/ratio.max()))
   if not scale:assert abs(bound-row['bound' if site=='core' else 'remote'])<1e-5
   errors=[float(1e6*abs(g).max()) for g in (first-1,b-1,first-b)]
   if not scale:baseline=errors[2]
   out.append(dict(site=site,valid=valid,scale=scale,first=errors[0],second=errors[1],diff=errors[2],fraction=errors[2]/baseline,bound=bound,passed=max(errors)<=500))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

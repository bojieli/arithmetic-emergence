from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 h=float(name.split('_')[1])
 t=np.arange(38401)*.5
 c=np.sqrt(.95/4);s=10/c
 use=(t>=11350)&(t<=12650)
 t0=t[use]
 stage=(t[8:-8]>=11424)&(t[8:-8]<=12576)
 def signal(u):
  z=u[:,13:].reshape(-1,3,125)
  return np.concatenate([(z-1)@proj,z.mean(axis=2)[:,:,None]],axis=2)
 def phase(z):
  q=z[:,:2];rho=z[:,2:3].real
  assert rho.min()>0
  r=rho[8:-8]
  y=q[8:-8]-1j*(velocity(q)-q[8:-8]*velocity(rho)/r)/(r*mass)
  p=np.unwrap(np.angle(y),axis=0)
  assert np.diff(p,axis=0).min()>0
  return p-p[0]
 def mapfield(b,eps,move):
  def shift(x):return eps*576*np.maximum(0.,1-((x-12000)/576)**2)**6/(12/np.sqrt(11)*(10/11)**5)
  l=shift(t0-s);r=shift(t0+s)
  f=1+(r-l)/(2*s)
  u=(f-1)*10/h if move else np.zeros_like(f)
  assert abs(u).max()<1
  x=t0*2+l+r
  j=np.floor(x).astype(int)
  z=np.zeros_like(b[use])
  for k in range(-2,4):
   w=np.ones_like(x)
   for m in range(-2,4):
    if k!=m:w*=((x-j-m)/(k-m))
   z+=w[:,None,None]*b[j+k]
  out=b[:,1].copy()
  out[use]=f[:,None]*(z[:,1]+.5*u[:,None]*(z[:,2]-z[:,0])+.5*u[:,None]**2*(z[:,2]+z[:,0]-2*z[:,1]))
  return out
 hist={};valid=True
 for n,path in enumerate([Path('../ae1771')/name.replace('1.5_','1.25_',1),Path(name)]):
  a=np.memmap(path.with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
  d=json.loads(path.read_text());digest=hashlib.sha256(a).hexdigest()
  assert d['sha256']==digest
  if n==0:ref=digest
  valid &= all(r['core'] and r['far'] and r['charge']<.001 and r['retention']>=.5 and r['overlap']<1e-8 and r['pre']<1e-8 and (r['arm']>2 or (r['energy']<=1e-5 and r['replay']<1e-8)) for r in d['rows'])
  b=signal(a[:,0]);p=phase(b[:,1])
  assert abs(mapfield(b,0.,True)-b[:,1]).max()<1e-12
  def age(z):
   q=phase(z)[stage]
   return np.column_stack([np.interp(q[:,k],p[:,k],t[8:-8]) for k in range(2)])
  for i,eps in [(1,.02),(2,-.02)]:
   hist[n,i]=[age(signal(a[:,j])[:,1]) for j in [i,i+2]]+[age(mapfield(b,eps,move)) for move in [False,True]]
 out=[]
 for i in [1,2]:
  def pairs(y):return np.column_stack([y[:,k]-y[:,l] for k in range(4) for l in range(k)])
  original,corrected,fixed,moving=[pairs(np.column_stack(z)) for z in zip(hist[0,i],hist[1,i])]
  for modified,y in enumerate([original,corrected]):
   rms=lambda z:float(np.sqrt(np.mean(z*z)))
   out.append(dict(arm=i,modified=modified,valid=bool(valid),signal=rms(y),fixed=rms(y-fixed),moving=rms(y-moving),ratio=rms(y-moving)/rms(y-fixed),ref=ref))
 return digest,out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def range_for(y,w):
 v=w-y
 def conditions(s):
  z=y+s*v
  return np.r_[np.imag(z[:-1].conj()*z[1:]),abs(z)**2-.0025*abs(z[0])**2]
 c=conditions(0);end=conditions(1);mid=conditions(.5)
 assert mid.min()>0
 a=2*(end+c-2*mid);b=end-c-a
 def exclude(reverse):
  u,v=(end,-2*a-b) if reverse else (c,b)
  idx=u < -1e-12
  if not idx.any():return 0.
  A,B,C=a[idx],v[idx],u[idx]
  peak=np.divide(-B,2*A,out=np.zeros_like(B),where=A<0)
  left=0.;right=.5
  for _ in range(32):
   t=(left+right)*.5
   top=np.maximum(C,C+t*(B+t*A))
   top=np.where((peak>0)&(peak<t),np.maximum(top,C+peak*(B+peak*A)),top)
   if top.min() < -1e-12:left=t
   else:right=t
  return left
 return exclude(False),1-exclude(True)
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 u=a[:,4]
 row=json.loads(Path(name).read_text())['rows'][4]
 assert row['lam']==1
 q=u[:,5:9:2]+1j*u[:,6:9:2]
 v=u[:,9:13:2]+1j*u[:,10:13:2]
 r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
 out=[]
 for site,y,w in [('core',q[8:-8],-1j*v[8:-8]/mass),('sensor',r[8:-8],-1j*velocity(r)/mass)]:
  lim=np.array([range_for(y[:,k],w[:,k]) for k in range(2)])
  center=(y+w)/2
  p=np.unwrap(np.angle(center),axis=0)
  z=(y[None,:,:]+lim.T[:,None,:]*(w-y)[None,:,:])/center
  jump=float(abs(np.angle(z)).max())
  assert z.real.min()>0 and jump<np.pi/2
  g=(w-y)/center
  for span in [0,24,48]:
   i,j=anchors[site+str(span)]
   idx=2400+np.array([i,j])[:,None]+np.arange(2*span+1)
   base=p[idx+2400]-p[idx]
   def bound(lo,hi):
    return float(1e6*(1-np.sqrt(min(1.,hi[0]/lo[1],hi[1]/lo[0]))))
   def calc(n):
    s=np.linspace(lim[:,0],lim[:,1],n+1)[:,None,None,:]-.5
    d0=np.angle(1+s*g[idx]);d1=np.angle(1+s*g[idx+2400])
    def low(d):return np.minimum(d[:-1],d[1:])
    def high(d):return np.maximum(d[:-1],d[1:])
    floor=(base+low(d1)-high(d0)).mean(2)-1e-8
    ceil=(base+high(d1)-low(d0)).mean(2)+1e-8
    assert floor.min()>0
    lo=(floor[:,0]/ceil[:,1]).min(0);hi=(ceil[:,0]/floor[:,1]).max(0)
    actual=(base+d1-d0).mean(2)
    h=actual[:,0]/actual[:,1]
    return bound(lo,hi),bound(h.min(0),h.max(0)),[bound(f,f) for f in h[[0,n//2,n]]],lo.tolist(),hi.tolist()
   one=calc(1)[0];coarse=calc(64)[0]
   fine,grid,readings,lo,hi=calc(1024)
   assert one<=coarse+1e-6 and coarse<=fine+1e-6 and fine<=grid+1e-6
   h=base.mean(1)
   original=bound(h[0]/h[1],h[0]/h[1])
   valid=row['retention']>=.5 and row['core'] and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
   out.append(dict(site=site,span=span,valid=valid,jump=jump,one=one,coarse=coarse,fine=fine,grid=grid,left=lim[0,0],right=lim[0,1],secondLeft=lim[1,0],secondRight=lim[1,1],original=original,lo=lo,hi=hi))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

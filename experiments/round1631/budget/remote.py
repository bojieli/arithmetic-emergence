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
  for count in [1,(len(p)-2401)//2400]:
   ds=[p[2400+k:]-p[2400:-k] for k in range(2400,2400*count+1,2400)]
   A,B=np.concatenate(ds).T
   assert min(A.min(),B.min())>3
   def limits(b):
    t=2*b+1e-8
    lower=.9995*(B-t)/(A+t);upper=(B+t)/(.9995*(A-t))
    i=int(lower.argmax());j=int(upper.argmin())
    return lower[i]>upper[j],i,j
   def locate(i):
    for n,d in enumerate(ds,1):
     if i<len(d):return [1204+i/2,n]
     i-=len(d)
   x=A/B
   baseline=1e6*(1-np.sqrt(x.min()/x.max()))
   if count==1:assert abs(baseline-row['bound' if site=='core' else 'remote'])<1e-6
   lo,hi=0.,1.
   for _ in range(40):
    mid=(lo+hi)/2
    if limits(mid)[0]:lo=mid
    else:hi=mid
   excluded,i,j=limits(lo)
   assert lo==0 or excluded
   out.append(dict(site=site,count=count,valid=valid,baseline=baseline,minimum=lo,capped=bool(limits(hi)[0]),lower=locate(i),upper=locate(j)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

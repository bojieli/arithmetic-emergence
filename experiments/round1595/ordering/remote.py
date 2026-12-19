def first(mask):
 ids=np.flatnonzero(mask)
 return int(ids[0]) if len(ids) else None
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in range(5):
  row=records[2*i];u=a[:,i]
  ratio=u[:,2]/u[0,1];charge=abs(u[:,4]/u[0,4]-1)
  z=u[:,5:9:2]+1j*u[:,6:9:2]-1j*(u[:,9:13:2]+1j*u[:,10:13:2])/mass
  p=np.unwrap(np.angle(z),axis=0)
  step=np.diff(p,axis=0)
  bad=(abs(z/z[0])<=.05).any(1)
  bad[1:]|=((step<=0)|(step>=np.pi)).any(1)
  assert (not bad.any())==row['core']
  assert abs(ratio.min()-row['retention'])<1e-10 and abs(charge.max()-row['charge'])<1e-10
  stop=first(bad|(ratio<.5)|(charge>=.001))
  d=p[8:-8][4800:]-p[8:-8][2400:-2400]
  assert (d>0).all()
  r=d[:,0]/d[:,1]
  limit=1e6*(1-np.sqrt(np.minimum.accumulate(r)/np.maximum.accumulate(r)))
  ends=4808+np.arange(len(r))
  selected=limit[ends<(stop if stop is not None else len(u))]
  fail=first(limit>500)
  def time(mask):
   j=first(mask)
   return j*.5 if j is not None else None
  out.append(dict(seed=row['seed'],h=row['h'],dt=row['dt'],target=row['lam'],minimum=float(ratio.min()),retention=time(ratio<.5),charge=time(charge>=.001),readout=time(bad),energy=row['energy'],stop=stop/2 if stop is not None else None,obstruction=float(ends[fail]/2) if fail is not None else None,full=float(limit[-1]),before=float(selected[-1]) if len(selected) else None,firstWindow=float(ratio[2931:5332].min()),lastWindow=float(ratio[16775:19176].min())))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

def peakrate(x):
 return float(max(abs(x).max(),abs(x[:,0]-x[:,1]).max()))
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in range(5):
  row=records[2*i]
  h,d,seed=row['h'],row['dt'],row['seed']
  rng=np.random.default_rng([1560,seed,int(name.split('_')[4]),round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,13:].reshape(-1,3,125)
  X=clean[:,:,perm]
  u=a[:,i]
  z=u[:,5:9:2]+1j*u[:,6:9:2]-1j*(u[:,9:13:2]+1j*u[:,10:13:2])/mass
  p=np.unwrap(np.angle(z),axis=0)
  rate=(p[4800:]-p[2400:-2400])/(p[2400]-p[0])-1
  assert abs(peakrate(rate)-max(row[k] for k in ['ordinary','central','firstpair']))<1e-9
  for j,noise in enumerate([1e-6,1e-5]):
   r=records[2*i+j]
   Y=X+rng.uniform(-noise,noise,X.shape)
   old,oldB=continuous(Y,h)
   for val,key in [(old,'estimate'),(oldB,'B')]:
    assert (val is None and r[key] is None) or abs(val-r[key])<1e-8
   P=Y[:9601]
   lam,B=extended(P,h)
   t=dict(seed=seed,h=h,dt=d,noise=noise,target=r['lam'],physical=r['physical'],lateSite=peakrate(rate[7201:]),baseline=r['joint'],initial=lam,B=B,first=False,accepted=False,exact=False,inferred=False,identified=False,readout=False,timing=False,late=False,joint=False)
   out.append(t)
   if B is None or B<=0 or lam is None:continue
   result=prune(P,h,lam)
   t['first']=result[3]
   if not t['first']:
    g=result[0]
    result=repair(P,h,lam,(g&g.T).sum(axis=0)<4)
   g,_,speed,ok,gap,_=result
   if not ok:continue
   t.update(refit(P,h,g,lam,B))
   t['accepted']=True
   t['exact']=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
   t['inferred']=bool(t['exact'] and np.ptp(speed)<=.05 and abs(np.sqrt(speed/.95)-1).max()<.01)
   t['identified']=bool(abs(t['value']-r['lam'])<.01 and abs(np.sqrt(B/.95)-1)<.01)
   reading=read_graph(Y,h,g,speed)
   if reading is None:continue
   age,valid=readout(reading[3])
   q=(clean[:,1]-1)@proj
   ref,validref=readout(q[8:-8]-1j*velocity(q)/mass)
   err=float(abs(age-ref).max())
   t['readout']=bool(valid and validref and t['inferred'] and abs(reading[2]-mass).max()<1e-8 and err<.05)
   drift=diff(age)-1
   t.update(err=err,rate=peakrate(drift),lateRate=peakrate(drift[7201:]))
   t['timing']=t['readout'] and t['rate']<=.0005
   t['late']=t['readout'] and max(t['lateRate'],t['lateSite'])<=.0005
   t['joint']=t['timing'] and t['physical'] and t['identified']
 return hashlib.sha256(a).hexdigest(),out
src=Path('analyze.py').read_text()
exec('def read_graph(trace,h,graph,speed):\n'+src[src.index(' eig,U='):src.index('def readout')])
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

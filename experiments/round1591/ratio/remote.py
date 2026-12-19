def stats(z):
 p=np.unwrap(np.angle(z),axis=0)
 d=p[4800:]-p[2400:-2400]
 assert np.all(d>0)
 r=d[:,0]/d[:,1]
 out={}
 for label,idx in [('fixed',[523,14367]),('scan',[int(r.argmin()),int(r.argmax())])]:
  out[label]=[[1204+j*.5,*d[j].tolist()] for j in idx]
 return out
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in range(5):
  row=records[2*i]
  u=a[:,i]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  v=u[:,9:13:2]+1j*u[:,10:13:2]
  remote=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
  for loc,z in [('exact',(q-1j*v/mass)[8:-8]),('core',q[8:-8]-1j*velocity(q)/mass),('remote',remote[8:-8]-1j*velocity(remote)/mass)]:
   out.append(dict(seed=row['seed'],h=row['h'],dt=row['dt'],target=row['lam'],loc=loc,**stats(z)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

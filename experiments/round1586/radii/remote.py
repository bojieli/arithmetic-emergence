def columns(x):return np.column_stack([x,x[:,0]-x[:,1]])
def phase(z):return np.unwrap(np.angle(z),axis=0)
def rates(z):
 p=phase(z)
 cal=(p[2384]-p[0])/1192
 freq=(p[12001:]-p[9601:-2400])/1200
 return freq,cal,columns(freq/cal-1)
def peak(r):return float(abs(r).max())
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in range(5):
  row=records[2*i]
  h,d,seed=row['h'],row['dt'],row['seed']
  u=a[:,i]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  z=q-1j*(u[:,9:13:2]+1j*u[:,10:13:2])/mass
  p=phase(z)
  raw=columns((p[4800:]-p[2400:-2400])/(p[2400]-p[0])-1)
  assert abs(peak(raw)-max(row[k] for k in ['ordinary','central','firstpair']))<1e-9
  def measured(q):return rates(q[8:-8]-1j*velocity(q)/mass)
  core=rates(z[8:-8])[2]
  fc,cc,site=measured(q)
  nearby=[measured((u[:,13:].reshape(-1,3,125)[:,j]-1)@proj) for j in range(3)]
  fr,cr,remote=nearby[1]
  idx=np.unravel_index(abs(remote).argmax(),remote.shape)
  local=columns((fr-fc)/cc)
  calibration=columns(fr*(1/cr-1/cc))
  check=peak(remote-site-local-calibration)
  assert check<1e-12
  out.append(dict(h=h,dt=d,seed=seed,target=row['lam'],raw=peak(raw[7201:]),aligned=peak(core),core=peak(site),velocity=peak(site-core),remote=peak(remote),inner=peak(nearby[0][2]),outer=peak(nearby[2][2]),start=float((9609+idx[0])*.5),channel=int(idx[1]),remoteAt=float(remote[idx]),siteAt=float(site[idx]),local=float(local[idx]),calibration=float(calibration[idx]),slope=float((nearby[2][2][idx]-nearby[0][2][idx])/(2*h)),check=check))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))

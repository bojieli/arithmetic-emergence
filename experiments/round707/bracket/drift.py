from compact import *
def radial(x,j):return x[4:52] if j==0 else x[100:]
def process(path):
 d=np.load(path)
 wc,*om=d['w0'];nu=2*wc-np.array(om)
 raw=np.memmap(path.with_suffix('.raw'),dtype=complex,mode='r',shape=(50000,148))
 t=np.arange(100000,500000,10);t=t-t.mean();win=np.hanning(len(t));win/=win.sum()
 f0=identify(raw[10000:,0],t,nu[0]-6e-5,win)
 def project(l,r,nu):
  t=np.arange(l,r,10); t=t-t.mean()
  E=np.exp(-1j*t[:,None]*nu)
  win=np.hanning(len(t));win/=win.sum()
  D=E.conj().T*win
  x=raw[l//10:r//10,:]
  y=np.linalg.solve(D@E,D@x)
  car=abs((win*np.exp(1j*wc*t))@x[:,3])
  return [[np.linalg.norm(radial(y[i],i)),abs(y[i,1+i]),car] for i in [0,1]]
 ans={"f":np.r_[nu,f0]}
 for W in [120000,160000,200000,240000,280000,320000]:
  starts=np.arange(100000,500001-W,10000)
  ans['w'+str(W)]=np.array([project(l,l+W,nu) for l in starts])
  ans["x"+str(W)]=np.array([project(l,l+W,np.r_[nu,f0]) for l in starts])
 np.savez_compressed('drift_'+path.name,**ans)
if __name__=='__main__':
 for p in sys.argv[1:]:process(Path(p))

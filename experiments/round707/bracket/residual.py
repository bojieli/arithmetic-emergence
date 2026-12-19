from drift import *
from scipy.signal import find_peaks
def run(path):
 d=np.load(path);wc,*om=d['w0'];nu=2*wc-np.array(om)
 raw=np.memmap(path.with_suffix('.raw'),dtype=complex,mode='r',shape=(50000,148))
 t=np.arange(100000,500000,10); t=t-t.mean()
 x=raw[10000:,0:4]
 win=np.hanning(len(t));win/=win.sum()
 E=np.exp(-1j*t[:,None]*nu);D=E.conj().T*win
 y=np.linalg.solve(D@E,D@x)
 n=8*len(t)
 xf=np.fft.ifft((x-E@y)*win[:,None],n,axis=0)*n
 v=np.fft.fftfreq(n,d=10)*2*np.pi
 peaks=[]
 for i in range(4):
  p=find_peaks(abs(xf[:,i]))[0]
  p=p[np.argsort(-abs(xf[p,i]))][:10]
  f=v[p]+(2*np.pi/10 if i<3 else 2*np.pi/10)
  print(path.stem,i,'offset x1e6, amplitude')
  print(np.array([(f-(nu[max(0,i-1)] if i<3 else wc))*1e6,abs(xf[p,i])]).T)
  if i==0:f0=identify(x[:,0],t,nu[0]-6e-5,win)
 print('f0',f0,'nu',nu)
 def measure(W,nu):
  p=[]
  for l in [100000,500000-W]:
   t=np.arange(l,l+W,10);t=t-t.mean()
   E=np.exp(-1j*t[:,None]*nu)
   win=np.hanning(len(t));win/=win.sum()
   D=E.conj().T*win
   x=raw[l//10:(l+W)//10,:]
   y=np.linalg.solve(D@E,D@x)
   p.append([np.linalg.norm(radial(y[i],i)) for i in [0,1]])
  return np.log(np.array(p[1])/p[0])*1e12/(400000-W)
 for W in [120000,200000,280000,320000]:
  print(W,measure(W,np.r_[nu,f0]))
if __name__=='__main__':
 for p in sys.argv[1:]:run(Path(p))

from drift import process,radial
from localfit import process as envelope
from score import *
import hashlib
for p in sys.argv[1:]:
 path=Path(p);stem=path.stem
 assert path.stat().st_size==118400000
 raw=np.memmap(path,dtype=complex,mode='r',shape=(50000,148))
 if path.parent==Path('.'):
  archive(p)
  file=path.with_suffix('.npz');process(file);envelope(file)
  f=np.load('drift_'+file.name)['f']
  x=raw[10000:];t=np.arange(100000,500000,10);t=t-t.mean()
  win=np.hanning(len(t));win/=win.sum()
  wc=np.load(file)['w0'][0]
  def proj(nu):
   E=np.exp(-1j*t[:,None]*nu)
   D=E.conj().T*win
   return np.linalg.solve(D@E,D@x)[:2]
  np.savez_compressed('triple_'+stem+'.npz',q=np.stack([proj(f),proj(f-2*wc),proj(f-3*wc)],axis=1),unif=np.max(np.abs(raw[:,[52,53,54,55,76,77,78,79]])))
  role='null'
 else:role='base'
 Path(role+'_'+stem+'.sha').write_text(hashlib.sha256(raw[:,3].tobytes()).hexdigest()+'\n')

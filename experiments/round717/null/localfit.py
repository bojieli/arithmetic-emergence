from compact import *
def process(name):
 file=Path(name)
 raw=np.memmap(file.with_suffix('.raw'),dtype=complex,mode='r',shape=(50000,148))
 nu=np.load('drift_'+file.name)['f']
 results={}
 for l,r in [(100000,500000),(100000,300000),(300000,500000),(50000,500000),(200000,500000)]:
  t=np.arange(l,r,10);t=t-t.mean()
  x=raw[l//10:r//10]
  t0=.5*(r-l)
  win=np.hanning(len(t));win/=win.sum()
  E=np.exp(-1j*t[:,None]*nu)
  F=np.concatenate([(t[:,None]/t0)**j*E for j in range(4)],axis=1)
  D=F.conj().T*win
  A=D@F;b=D@x
  for j in range(1,4):
   n=3*(j+1);y=np.linalg.solve(A[:n,:n],b[:n])
   pairs=[]
   for i in range(2):
    rad=slice(4,52) if i==0 else slice(100,None)
    g=np.vdot(y[i,rad],y[i+3,rad])/np.linalg.norm(y[i,rad])**2/t0
    h=y[i+3,i+1]/y[i,i+1]/t0
    pairs.append([g,h])
   results[f'w{l}_{r}_{j}']=np.array(pairs)
 np.savez_compressed('fit_'+file.name,**results)
if __name__=='__main__':
 for p in sys.argv[1:]:process(p)

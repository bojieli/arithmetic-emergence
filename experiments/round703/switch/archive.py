from score import *
for name in sys.argv[1:]:
 if Path(name).stat().st_size!=48000000:continue
 key,dt=Path(name).stem.split('_');dt=float(dt)
 y=np.memmap(name,dtype=complex,mode='r',shape=(30000,100))
 t=np.arange(30000)*10;data={}
 valid=[(100000,300000),(100000,200000),(200000,300000),(20000,100000),(5000,20000)]
 for i,(l,r) in enumerate(valid):
  y0=y[l//10:r//10]
  # Preserve three complex line projections to rescore radial action and signed flux
  wc,om=measure(y,key,dt,l,r)[:2]
  win=np.hanning(len(y0));win/=win.sum()
  out=np.stack([(win*np.exp(1j*w*t[:len(win)]))@y0 for w in [2*wc-om,-om,-wc-om]])
  data[f'z{i}']=out
  data[f'w{i}']=[wc,om]
 data['windows']=np.array(valid)
 np.savez_compressed(Path(name).stem+'.npz',**data)

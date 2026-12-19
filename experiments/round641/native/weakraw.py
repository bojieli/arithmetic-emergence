from pathlib import Path
import numpy as np,sys
for f in sys.argv[1:]:
 _,seed,h,dt=Path(f).stem.split('_')
 dt=float(dt)
 names=[f'multi360_weak_1_{dt}_0_0.01193.npz',f'multi360_weak_1_{dt}_0_0.012045.npz']+[f'fine395_weak_1_{dt}_{tag}.npz' for tag in ['1_0.407','0_0.407','0_0.81374']]
 models=[]
 for name in names:
  a=np.load(name);j=int(a['mode']);vec=a['x'][j+4]
  models.append((j,a['z'].imag-j*a['w'],vec,a['z'].real,abs(a['coeff'][2 if float(seed)>0 else 0])))
 y=np.memmap(f,dtype=float,mode='r',shape=(Path(f).stat().st_size//1000,25,5))
 t=np.arange(0,200000,20)
 win=np.hanning(len(t));win/=win.sum()
 out=[]
 for b in range(0,len(y)-len(t)+1,len(t)):
  a=np.fft.fft(y[b:b+len(t)],axis=-1)/5
  row=[]
  for j,freq,v,_,_ in models:
   x=a[:,:,2*j%5];z=x@v.conj()
   center=freq
   for dx in [3e-6,5e-7,1e-7,2e-8,4e-9]:
    fs=center+dx*np.arange(-5,6)
    coeff=(np.exp(-1j*fs[:,None]*t)*win)@z
    center=fs[np.argmax(abs(coeff))]
   c=(win*np.exp(-1j*center*t))@x
   row.append([center,abs(c@v.conj()),np.linalg.norm(c)])
  out.append(row)
 np.savez_compressed(Path(f).stem+'_summary.npz',measure=out,pred=np.array([[j,f,g,c] for j,f,_,g,c in models]))
 print(f,len(out),flush=True)

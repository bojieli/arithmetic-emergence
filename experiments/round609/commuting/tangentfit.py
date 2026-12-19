from pathlib import Path
import numpy as np
for p in sorted(list(Path('.').glob('tan_*.txt'))+list(Path('.').glob('extra_*.txt'))):
 y=np.loadtxt(p,skiprows=1)
 label,f,m,q,seed,h,dt,T,*e=p.stem.split('_')
 t=y[:,0];norm=y[:,5]
 mask=(t>=5000) if m=='uniform' or f=='weak' else ((t>=400)&(t<=1000))
 slope=lambda x:np.polyfit(t[mask],x[mask],1)[0]
 if mask.sum()<10:continue
 if e and float(e[0]) and m=='uniform':
  z=y[:,8::2]+1j*y[:,9::2]
  phi=np.unwrap(np.angle(z*z[:,0,None].conj()),axis=0)
  c=np.cos(2*np.pi*np.arange(3)/5)
  ph=2/5*phi@(c*np.array([1,2,2]))
  print(p.stem,'dwdA',slope(ph)/float(e[0]),'final phase',ph[-1],'amplitude CV',np.std(abs(z[-1]))/np.mean(abs(z[-1])))
 else:
  print(p.stem,'norms',np.round([norm[0],np.max(norm),norm[-1]],6),'min E100',round(y[:,2].min(),7),'slopes norm phase gamma',slope(norm),slope(y[:,7]),slope(np.log(norm)))

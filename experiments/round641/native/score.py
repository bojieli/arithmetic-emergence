from pathlib import Path
import numpy as np
for p in sorted(Path('.').glob('*_r641.npz')):
 _,e,h,dt,_=p.stem.split('_')
 d=np.load(p);t=d['t'];lines=d['lines']
 print(p.stem)
 mode=np.linalg.norm(lines[:,:,1:],axis=-1)
 table=np.c_[t,mode]
 for i,target in enumerate(['1_0.0','0_0.78765','0_0.78872','0_0.44869'],1):
  a=np.load(f'mixed_{float(h):g}_{float(dt)}_{target}.npz')
  vec=a['x'][int(a['mode'])+4]
  v=abs(lines[:,i,1:]@vec.conj());table=np.c_[table,v]
  mask=(t>=30000)&(t<=210000)
  slope,c=np.polyfit(t[mask],np.log(v[mask]),1)
  print(i,'pred',a['z'].real,abs(a['coeff'][2 if float(e)>0 else 0]),'meas',slope,np.exp(c),'overlap',np.median(v[mask]/mode[mask,i]),'R2',1-np.var(np.log(v[mask])-slope*t[mask])/np.var(np.log(v[mask])))
 np.savetxt(p.stem+'.txt',table,fmt='%.9g')
 if float(e)>0:
  for i in [0,10,20,30,40,45,50]:
   print('time',table[i,:6], 'k2 peak even',d['peaks'][i,1,0,:3].round(6).tolist(),'k1 even',d['peaks'][i,2,0,:3].round(6).tolist())

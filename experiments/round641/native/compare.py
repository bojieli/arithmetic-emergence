from loss import *
for p in sorted(Path('.').glob('*_r641_r64*.npz')):
 _,e,h,dt,_,ref=p.stem.split('_')
 d=np.load(p);t=d['t'];lines=d['lines']
 mask=(t>=30000)&(t<=210000)
 g=1.00361 if ref=='r642' else 1.
 print(p.stem,t[-1],-lines[mask,0,0].real.mean())
 mode=np.linalg.norm(lines[:,:,1:],axis=-1)
 table=np.c_[t,mode]
 for i,target in enumerate(probes,1):
  a=np.load(f'mixed_1_{float(dt)}_{target}.npz')
  vec=a['x'][int(a['mode'])+4]
  v=abs(lines[:,i,1:]@vec.conj());table=np.c_[table,v]
  slope,c=np.polyfit(t[mask],np.log(v[mask]),1)
  w=a['w'];peak=g*(a['z'].imag-int(a['mode'])*w)
  print(i,'pred %.8f %.6g %.4g meas %.8f %.6g %.4g overlap %.5f R2 %.5f'%(peak,a['z'].real*g,abs(a['coeff'][2 if float(e)>0 else 0]),lines[mask,i,0].real.mean(),slope,np.exp(c),np.median(v[mask]/mode[mask,i]),1-np.var(np.log(v[mask])-slope*t[mask])/np.var(np.log(v[mask]))))
 np.savetxt(p.stem+'.txt',table,fmt='%.9g')

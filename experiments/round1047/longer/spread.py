import numpy as np
for w in [1440,2880]:
 t=np.arange(3585)
 for group in [['l','m','p'],['l','m','p','414']]:
  E=np.array([[np.load(f'{q}_{w}_{s}.npz')['e'] for q in group]for s in [1,-1]])*1e6
  for name,i in [('active',abs(t-1820)<=w//2),('late',(t>=1820+w//2+209)&(t<=1820+w//2+289))]:
   D=np.ptp(E[:,:,i],axis=1)
   print(w,group[-1],name,'RMS span',np.mean(D**2,axis=(0,1))**.5,'peak',D.max(axis=(0,1)))

import numpy as np
from pathlib import Path
def load(k):
 a=np.loadtxt(k+'.txt')
 if k=="pinned_290":a=a[:401]
 assert a.shape==(301 if k=='period_720' else 401,31)
 assert np.isfinite(a).all() and (a[:,0]==np.arange(0,len(a)*2,2)).all()
 return np.column_stack((a[:,16],a[:,21]/a[0,11],a[:,30]/a[0,11],(a[:,11]+a[:,12])/a[0,11]-1))
for f,typ,ns in [('big_940','radial',[230,290,400,500]),('giant_940','strong',[290,400])]:
 if not Path(f+'.txt').exists():continue
 x=load(f)
 print(f,'core final mean min max 2R budget',x[300:,1].mean(),x[300:,1].min(),x[300:,1].max(),x[300:,2].mean(),abs(x[:,3]).max())
 if f=='big_940':
  print('vs 720 maximum at 0..600',np.max(abs(x[:301]-load('period_720')),axis=0))
 for n in ns:
  for nm in [typ,'pinned'] if typ=='radial' else [typ]:
   y=load(nm+'_'+str(n))
   dif=y[300:,:3]-x[300:,:3]
   print(nm,n,'rms',np.sqrt(np.mean(dif**2,axis=0)),'maximum',np.max(abs(dif),axis=0))

from pathlib import Path
import numpy as np
pred=[[int(x.split()[2]) for x in z.splitlines()[1:] if x] for z in Path('transforecast.txt').read_text().split('grid ')[1:]]
base=np.array([int(x.split()[2]) for x in Path('second.txt').read_text().splitlines()[:6]])
for j,row in zip([653,652],pred):
 obs=[]
 for f in sorted(Path('../../round'+str(j)).glob('*/all_*_.0*.txt')):
  t,E=np.loadtxt(f,usecols=(0,6)).T
  E/=np.median(E[(t>=5000)&(t<=20000)])
  obs.append(int(t[E<.99][0]))
 err=100*(np.array(row)/obs-1);ref=100*(base/obs-1)
 for seed,p,o,e,r in zip(range(650,656),row,obs,err,ref):print(j,seed,p,o,round(e,4),round(r,4))
 print('MAE',np.mean(abs(err)),np.mean(abs(ref)))

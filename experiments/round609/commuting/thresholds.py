from pathlib import Path
import numpy as np
for file in sorted(Path('../../round631/extended').glob('mixed_swap_*.txt')):
 seed,dt=map(float,file.stem.split('_')[-2:])
 vals=next(x for x in open('power.txt') if x.startswith('joint ') and list(map(float,x.split()[1:3]))==[dt,seed])
 t,E=np.loadtxt(file,usecols=(0,6)).T;E=E/np.median(E[(t>=5000)&(t<=20000)])
 print(file.name,'through',t[-1])
 for target,est in zip([.0001,.001,.01,.1],map(float,vals.split()[3:])):
  o=t[E<1-target]
  print(target,'estimate',round(est),'obs',o[0] if len(o) else None,'frac',o[0]/est-1 if len(o) else None)

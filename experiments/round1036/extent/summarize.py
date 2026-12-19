import numpy as np
for rad in [96,200]:
 a=np.load('new414.npz')['A']
 r=np.arange(len(a))*.02
 U=np.load(str(rad)+'iso.npz')['a']
 import sys
 sys.path.insert(0,'../../round791/uniform')
 from init import profile,c
 _,v=profile('new414')
 p=(v[0].std((0,1))**2)*r*r
 w=np.clip((rad-r*c)/(16 if rad==96 else 32),0,1)
 w=w**3*(10+w*(-15+6*w))
 print(rad,'loss',1-p@w**2/p.sum())
 text=open('results.log').read().splitlines()
 for sched in ['dense','random']:
  if sched=='dense':
   z=np.array([np.fromstring(line.split('[')[1].split(']')[0],sep=' ') for line in text if line.startswith('wide '+str(rad)+' ')])
   print(sched,'rms',np.sqrt((z[:,:2]**2).mean(0)),'late',abs(z[:,2:]).mean(0))

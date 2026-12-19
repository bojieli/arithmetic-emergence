from inspectwalk import *
from pathlib import Path
labels=['reference','bare','center','weighted','R96','R36','R48','R24','global','coordW','coordB']
for p in sorted(Path('.').glob('coord[0-9]*.npz')):
 a=np.load(p);z=a['x']
 E=z[:,:4].sum(1)
 x=z[:,18:]
 print(p, 'energy reference',E[0]/125/(2*c**3))
 print('mode dEppm kinetic graph radial axial fluxDefect% odd% initDefect% rmsShift maxShift centroid momentum neutral%')
 for k,y in enumerate(z):
  b=np.r_[(E[k]-E[0])*1e6/E[0],(y[:4]-z[0,:4])*1e6/E[0],100*np.sqrt([y[4]/y[5],y[7]/y[6],y[8]/z[0,6]]),np.sqrt(y[15]/y[11]),abs(x[k]).max(),y[9]/y[6],-y[10]*c/E[k],100*np.sqrt(y[13]/y[6])]
  print(labels[k],*['%.7g'%u for u in b])

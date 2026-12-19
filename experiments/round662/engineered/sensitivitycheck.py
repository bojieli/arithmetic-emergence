from pathlib import Path
import numpy as np
def onset(g,P,c):return np.log1p(2*g*.01*11.1054/P/abs(c)**2)/(2*g)
for p in sorted(Path('.').glob('sens*.npz')):
 f=np.load(p);b=f['coeff'];g=f['z'].real;P=f['power'].sum()
 print(p.name,'gamma',g,'power',P)
 for mode in ('zero','seed620','boost','boost10','cancel','minimum','opposite'):
  q=np.load(mode+'.npz')['pert'];c=b[0]+b[1:]@q
  print(mode,abs(c),round(onset(g,P,c)))

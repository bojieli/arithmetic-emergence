from pathlib import Path
import numpy as np
for name in ['radial_230','radial_290','fine_290','radial_400','radial_500','strong_290','strong_400']:
 if not Path(name+'.txt').exists():continue
 a=np.loadtxt(name+'.txt')
 b=a[a[:,0]>=600];assert len(b)==101
 print(name,'mean,min,max,2R,budget',*np.round(np.array([b[:,21].mean(),b[:,21].min(),b[:,21].max(),b[:,30].mean(),max(abs(a[:,11]+a[:,12]-a[0,11]))])/a[0,11],7))

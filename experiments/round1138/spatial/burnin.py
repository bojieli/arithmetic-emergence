from pathlib import Path
from compare import *
def safe(phase,threshold):
 # last failing start computed via independent suffix extrema
 ids=np.arange(2000,8001)
 j=np.searchsorted(T,T[ids]+1000)
 ok=j<=8000
 i=ids[ok];j=j[ok]
 valid=[]
 for a in [-1,1]:
  z=a*(phase-T)-threshold*1e-6*T
  delta=np.maximum.accumulate(z[::-1])[::-1][j]-z[i]
  valid.append(delta<=1e-8)
 failed=i[~np.logical_and(*valid)]
 return 2000 if len(failed)==0 else int(failed[-1]+1)
for path in paths:
 r,m=(sensor(path,tag)[0] for tag in ['rest','axial'])
 age=PchipInterpolator(r,t)(m)
 print(path,[(b,safe(age,b)) for b in [50,100,150,200,300,400,500]])
 for cut in [2000,2500,3000,4000,5000]:
  y=scan(age[cut-2000:],T[cut-2000:],1000)
  print('cut',cut,'worst',y['worst'],y['i']+cut-2000,y['j']+cut-2000)

import numpy as np,glob
for f in sorted(glob.glob('*_1e-05_*.txt')):
 a=np.loadtxt(f)
 if not len(a):continue
 t=a[:,0]
 print(f,t[-1])
 for j in (5,6,7):
  E=a[:,j];ratio=E/np.median(E[(t>=5000)&(t<=20000)])
  print((j-4)*50,round(ratio[-1],6),*[next(iter(t[ratio<x]),None) for x in (.99,.9)])

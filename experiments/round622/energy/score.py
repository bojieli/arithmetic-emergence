import numpy as np,glob
for f in sorted(glob.glob('mixed_*.txt')):
 a=np.loadtxt(f)
 if not len(a):continue
 t=a[:,0]
 ref=np.loadtxt('../../round621/long/'+f)[::10]
 n=min(len(a),len(ref))
 print(f,t[-1],'proxy difference',np.max(abs(a[:n,:5]-ref[:n])))
 for j in (5,6,7):
  E=a[:,j];ratio=E/np.median(E[(t>=5000)&(t<=20000)])
  print((j-4)*50,round(ratio[-1],6),*[next(iter(t[ratio<x]),None) for x in (.99,.9)])

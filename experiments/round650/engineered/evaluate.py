import glob,numpy as np
for f in sorted(glob.glob('*_.05.txt'))+['../../round629/boundary/mixed_0_.05.txt']:
 t,e=np.loadtxt(f,usecols=(0,6)).T
 ratio=e/np.median(e[(t>=5000)&(t<=20000)])
 print(f,t[-1],ratio[-1],*[next(iter(t[ratio<1-v]),None) for v in [.0001,.001,.01,.1]])

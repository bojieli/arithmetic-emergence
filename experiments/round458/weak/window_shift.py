import glob,numpy as np
for f in sorted(glob.glob('*.txt')):
 if f.split('_')[0] not in ('distant','refine','outside'):continue
 a=np.loadtxt(f,skiprows=1);t=a[:,0]
 if t[-1]<40000:continue
 x=a[:-1].reshape(8,-1,a.shape[1]).mean(axis=1)
 print(f,'5000-window start 5,10,15,20,25,30k against 35k energy %', ' '.join('%.6g'%v for v in 100*(x[-1,6]-x[1:-1,6])/a[0,4]))

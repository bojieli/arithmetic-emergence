import numpy as np, glob
for f in sorted(glob.glob('*.txt')):
 if f.split('_')[0] not in ('distant','refine','control'):continue
 a=np.loadtxt(f,skiprows=1);t=a[:,0]
 if t[-1]<40000:continue
 x=a[:-1].reshape(8,-1,a.shape[1]).mean(axis=1)
 print(f,'ΔF500 %',' '.join('%.5g'%v for v in 100*np.diff(x[:,6])/a[0,4]),'E250 start/end','%.6g %.6g'%(x[1,2],x[-1,2]), 'min E250/E0 %.5g'%(a[:,2].min()/a[0,4]))

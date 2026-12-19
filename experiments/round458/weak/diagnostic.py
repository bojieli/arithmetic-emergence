import glob,numpy as np
for f in sorted(glob.glob('*.txt')):
 if f.split('_')[0] not in ('distant','refine','control','outside','control2'):continue
 a=np.loadtxt(f,skiprows=1);t=a[:,0]
 if t[-1]<40000:continue
 x=a[:-1].reshape(8,-1,a.shape[1]).mean(axis=1)
 print(f, 'E250 min fraction %.6f'%min(a[:,2]/a[0,4]),'net kinematic I span (ppm) %.6f'%(1e6*np.ptp(a[:,8]+a[:,9])/a[0,8]), 'last-I change (ppm) %.6f'%(1e6*(x[-1,8]+x[-1,9]-x[-2,8]-x[-2,9])/a[0,8]), 'ΔF500 %',' '.join('%.5g'%v for v in 100*np.diff(x[:,6])/a[0,4]))

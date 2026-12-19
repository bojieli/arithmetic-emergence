import glob,numpy as np
print('run Etrans% dF% -dE500% -dE250% -dI% +IF% -dItot(ppm) global_Eerr(ppm) dWork%')
for f in sorted(glob.glob('*.txt')):
 if not f.startswith(('distant','refine','control','outside','control2')):continue
 a=np.loadtxt(f,skiprows=1);t=a[:,0]
 if t[-1]<40000:continue
 x=a[(t>=5000)&(t<10000)].mean(0);y=a[(t>=35000)&(t<40000)].mean(0);d=y-x
 e=a[0,4];I=a[0,8]
 print(f,*['%.6g'%v for v in [100*x[6]/e,100*d[6]/e,-100*d[3]/e,-100*d[2]/e,-100*d[8]/I,100*d[9]/I,-1e6*(d[8]+d[9])/I,1e6*(d[4]+d[7])/e,100*d[7]/e]])

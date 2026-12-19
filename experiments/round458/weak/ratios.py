import glob,numpy as np
for f in sorted(glob.glob('*.txt')):
 if f.split('_')[0] not in ('base','time','fine','far','refine','distant'):continue
 w=float(f.split('_')[1][:-4]);a=np.loadtxt(f,skiprows=1);t=a[:,0]
 if t[-1]==40000:
  x=a[(t>=5000)&(t<10000)].mean(0);y=a[(t>=35000)&(t<40000)].mean(0)
 elif t[-1]==15000:
  x=a[(t>=5000)&(t<6000)].mean(0);y=a[(t>=14000)&(t<15000)].mean(0)
 else:continue
 d=y-x
 print(f,'dEflux',round(d[6],7),'dIflux',round(d[9],7),'ratio',round(d[6]/d[9],6),'ω',w)

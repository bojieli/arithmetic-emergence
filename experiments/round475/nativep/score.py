import glob,numpy as np
for f in sorted(glob.glob('*.dat')):
    y=np.loadtxt(f,skiprows=1)
    if y.ndim<2 or y[-1,0]<399.9:continue
    t=y[:,0]
    width=np.ptp(y[t<400],axis=0)
    print(f,'init E, Q80, early widths E20,Q80',*[f'{v:.7g}' for v in [y[0,4],y[0,8],width[1],width[8]]])
    if t[-1]<1599.9:continue
    def mean(x):return y[(t>=x)&(t<x+200)].mean(axis=0)
    for lo,hi in [(400,1400),(600,1200)]:
        d=(mean(hi)-mean(lo))/(hi-lo)
        print(' ',lo,hi,'flux E80loss work balance Qloss Qflux torque',*[f'{v:.6g}' for v in [d[6],-d[3],d[7],d[4]+d[7],-d[8],d[9],d[8]+d[9]]])

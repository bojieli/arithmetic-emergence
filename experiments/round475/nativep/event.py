import glob,numpy as np
for f in sorted(glob.glob('*.well')+glob.glob('*.test')):
    x=np.loadtxt(f,skiprows=1)
    y=x[x[:,0]<=3000]
    idx=np.flatnonzero(y[:,1]<.5*y[0,1])
    q=y[-1]
    print(f, 't',q[0],'t50', y[idx[0],0] if len(idx) else '-','E20min, final E20 E80 Etot Q80 work, max balance error',*[f'{v:.6g}' for v in [y[:,1].min(),q[1],q[3],q[6],q[10],q[9],abs(y[:,6]+y[:,9]-y[0,6]).max()]])

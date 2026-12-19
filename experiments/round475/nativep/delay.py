import glob,numpy as np
for f in sorted(glob.glob('*first*.well')+glob.glob('*first*.test')+glob.glob('*.ext')):
    y=np.loadtxt(f,skiprows=1)
    def first(mask):
        t=y[mask,0]
        return t[0] if len(t) else np.nan
    print(f,'finaltime',y[-1,0],'Q deficit times',*[first(y[:,10]<y[0,10]-j) for j in [1e-4,.001,.01,.1,1]],'t50',first(y[:,1]<.5*y[0,1]),'min E20, end E80 work, peak balance err',*[round(z,7) for z in [min(y[:,1]),y[-1,3],y[-1,9],np.max(abs(y[:,6]+y[:,9]-y[0,6]))]])

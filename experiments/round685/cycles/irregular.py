import numpy as np, csv
from cases import cases
from estimate import ticks
with open('irregular.csv','w') as f:
 w=csv.writer(f);w.writerow('case thinning seed exchange error'.split())
 for i,c in enumerate(cases):
    y=np.load(f'traces/{i}.npz')['y']
    p=np.unwrap(np.angle(y[:,2:7:3]+1j*y[:,3:7:3]),axis=0)/(2*np.pi)
    j=np.where(y[:,7]==1)[0];k=np.where(y[:,7]==-1)[0]
    for thin in [1,5,20]:
        for seed in range(10):
            rng=np.random.default_rng(seed+100*i+685)
            def detect(l):
                u=y[:,1+3*l]*(1 if l else -1)
                n=np.r_[0,np.cumsum(rng.integers(1,thin+1,len(u)))]
                n=n[n<len(u)]
                z=u[n]
                ind=1+np.where((z[1:-1]>.0004)&(z[1:-1]>z[:-2])&(z[1:-1]>=z[2:]))[0]
                if len(ind)!=3:return n,None
                a=n[ind-1];b=n[ind];d=n[ind+1]
                x=p[:,l];left=(u[b]-u[a])/(x[b]-x[a]);right=(u[d]-u[b])/(x[d]-x[b])
                return n,.5*(x[a]+x[b])-left*(x[d]-x[a])/(2*(right-left))
            na,ar=detect(0);nb,br=detect(1)
            for r in range(3):
                err=np.nan
                if ar is not None and br is not None:
                    sa=p[k[r-1] if r else 0,0]+1.3
                    sb=p[j[r],1]+1.3
                    mid=ticks(sa,ar[r],p[na,0],y[na,8],.125,3.77)
                    err=np.mean(np.interp([br[r],sb],p[:,1],p[:,0]))-mid
                w.writerow([i,thin,seed,r+1,err])

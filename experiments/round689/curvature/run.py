import numpy as np, subprocess,csv
from observer import infer
from cases import cases
from pathlib import Path
def run(i,c):
    D,sig,phase,mixed,amp,h,dt=c
    args=[D,h,dt,810,6*D+135,20,amp,sig,3,1e-5,mixed,5,phase]
    Y=np.frombuffer(subprocess.check_output(['./pulse',*map(str,args)]),dtype=np.float64).reshape(-1,480)
    a=Y[:,:475].reshape(-1,19,25)
    p=np.unwrap(Y[:,-3:-1],axis=0)/(2*np.pi)
    if i<14:
        prior=np.load(f'../../round685/cycles/traces/{i}.npz')['y']
        assert np.max(abs(prior[:,1]-Y[:,-5]))<1e-11 and np.array_equal(prior[:,7],Y[:,-1])
    e=[]
    for j,s in ((-4,1),(-5,-1)):
        u=Y[:,j]*s
        k=np.where((u[1:-1]>.0004)&(u[1:-1]>u[:-2])&(u[1:-1]>=u[2:]))[0]+1
        if len(k)!=3 or not np.array_equal(k+1,np.where(Y[:,-1]==s)[0]):
            print('FAIL EVENTS',i,k);return
        e.append((k,k+.5*(u[k-1]-u[k+1])/(u[k-1]-2*u[k]+u[k+1])))
    (jb,tb),(ja,ta)=e
    for r in range(3):
        n=np.arange(len(a))
        lo=p[ja[r-1]+1 if r else 0,0]+1.3
        hi=np.interp(ta[r],n,p[:,0])
        Bsend=np.interp(p[jb[r]+1,1]+1.3,p[:,1],n)
        truth=np.mean(np.interp([tb[r],Bsend],n,p[:,0]))
        start=np.interp(lo,p[:,0],n)
        frac=(np.interp(.5*(lo+hi),p[:,0],n)-start)/(ta[r]-start)
        for label,step,noise in [('drift',12,0),('full',1,0),('stress',30,0),('quiet',12,1e-12),('noise',12,1e-10),('large',12,1e-8)]:
            for seed in range(1 if step==1 else 5):
                rng=np.random.default_rng(6890000+1000*i+100*r+seed)
                u=int(start)-2;v=int(np.ceil(ta[r]))+2
                if step==1:ix=np.arange(u,v+1)
                else:
                    a0,b0=(4,step) if seed%2==0 else (step,4)
                    mid=(u+v)//2
                    first=u+np.cumsum(rng.integers(1,a0+1,v-u))
                    last=mid+np.cumsum(rng.integers(1,b0+1,v-u))
                    ix=np.r_[u,first[first<mid],mid,last[last<v],v]
                scale=10**rng.uniform(-3,3)
                x=a[ix].copy()
                if noise:x+=rng.normal(0,noise,x.shape)
                val=infer(x,h,lo,hi,scale)
                row=[i,r+1,label,seed,len(ix),scale]+[truth-val.get(k,np.nan) for k in ['curve','count','raw','wrong']]+[val.get('fraction',np.nan)-frac,val.get('scaleError',np.nan),val.get('minDen',np.nan)]
                writer.writerow(row)
    print('done',i,flush=True)
with open('scores.csv','w') as out:
    writer=csv.writer(out)
    writer.writerow('case exchange setting seed snapshots scale curve count raw wrong frac scale_error min_den'.split())
    for i,c in enumerate(cases):run(i,c);out.flush()

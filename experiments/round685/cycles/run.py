from cases import cases
from estimate import estimate
from pathlib import Path
import numpy as np, csv, subprocess, io
rng=np.random.default_rng(685)
root=Path('traces')
root.mkdir(exist_ok=True)
def score(i,c):
    D,sig,phase,mixed,amp,h,dt=c
    args=[D,h,dt,810,6*D+135,20,amp,sig,3,1e-5,mixed,5,phase]
    y=np.loadtxt(io.BytesIO(subprocess.check_output(['./pulse',*map(str,args)])))
    np.savez_compressed(root/f'{i}.npz',y=y)
    p=np.unwrap(np.angle(y[:,2:7:3]+1j*y[:,3:7:3]),axis=0)/(2*np.pi)
    R=y[:,8]
    ok=np.all((np.diff(p,axis=0)>0)&(np.diff(p,axis=0)<.5)) and np.all(y[:,8:]>0)
    events=[]
    for j,s in ((4,1),(1,-1)):
        u=y[:,j]*s
        k=np.where((u[1:-1]>.0004)&(u[1:-1]>u[:-2])&(u[1:-1]>=u[2:]))[0]+1
        ok=ok and np.array_equal(k+1,np.where(y[:,7]==s)[0]) and len(k)==3
        events.append((k,k+.5*(u[k-1]-u[k+1])/(u[k-1]-2*u[k]+u[k+1])))
    print(i,c,'valid',ok,'peaks',*[e[0].tolist() for e in events],'min step',np.diff(p,axis=0).min(),flush=True)
    gain=np.exp(rng.uniform(np.log(.2),np.log(5)))
    if not ok:return
    (jb,tb),(ja,ta)=events
    for r in range(3):
        n=y[:,0]
        a0=p[ja[r-1]+1 if r else 0,0]+1.3
        b0=np.interp(tb[r],n,p[:,1])
        b1=p[jb[r]+1,1]+1.3
        a1=np.interp(ta[r],n,p[:,0])
        # Provide only local phase and momentum records bracketing A events.
        i0=np.searchsorted(p[:,0],a0)-1;i1=np.searchsorted(p[:,0],a1)+1
        pred=estimate(a0,a1,b0,b1,p[i0:i1,0],R[i0:i1],gain)
        sendA=np.interp(a0,p[:,0],n)
        sendB=np.interp(b1,p[:,1],n)
        true=(b0+b1-np.interp(tb[r],n,p[:,0])-np.interp(sendB,n,p[:,0]))/2
        legs=(tb[r]-sendA,sendB-tb[r],ta[r]-sendB)
        assert np.min(legs)>0
        mid=np.interp(.5*(sendA+ta[r]),n,p[:,0])
        amb=np.interp(.5*(sendB+tb[r]),n,p[:,0])
        rows.append(dict(case=i,exchange=r+1,gain=gain,elapsed=a1-a0,truth=true,flight=amb-mid,turn=(b0+b1)/2-true-amb,**{k:v-true for k,v in pred.items()}))
rows=[]
for i,c in enumerate(cases):score(i,c)
with open('score.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0])
    w.writeheader();w.writerows(rows)
for key in list(rows[0])[5:]:
    print(key,'maxes',*(round(max([abs(row[key]) for row in rows if row['case']==i],default=np.nan),6)for i in range(len(cases))))

import numpy as np,subprocess,csv
from pathlib import Path
exec(Path('../../round685/cycles/cases.py').read_text())
for D,sig,psi in [(51,8,-.22),(55,11,1.85),(63,15,-1.1),(73,10.5,2.92)]:
 for mixed in (0,1):cases.append((D,sig,psi,mixed,.001,.25,.1))
def ph(X):
    Z=(X-1)@np.exp(-4j*np.pi*np.arange(5)/5)
    return np.unwrap(np.angle(Z))/(2*np.pi),abs(Z)
def peaks(S,sgn):
    z=sgn*S
    return np.where((z[1:-1]>.0004)&(z[1:-1]>z[:-2])&(z[1:-1]>=z[2:]))[0]+1
def estimate(X,z0,lo,hi):
    p,a=ph(X)
    p+=np.rint(lo-p[0])
    if np.min(np.diff(p))<=0 or p[0]>lo or p[-1]<hi:return [np.nan]*5
    linear=p-np.arccos(np.minimum(1.,(a/z0)**2))/(4*np.pi)
    l,r=np.interp([lo,hi],p,linear)
    k=np.where((linear[:-1]<=.5*(l+r))&(linear[1:]>.5*(l+r)))[0]
    phase=np.interp(.5*(l+r),linear[k[0]:k[0]+2],p[k[0]:k[0]+2]) if len(k)==1 else np.nan
    raw=.5*(lo+hi)
    n=np.arange(len(p))
    return phase,raw,np.interp(.5*np.interp([lo,hi],p,n).sum(),n,p), (np.interp(raw,p,linear)-l)/(r-l),np.sum(np.diff(linear)<=0)
def run(i,c):
    D,sig,psi,mixed,amp,h,dt=c
    args=[D,h,dt,810,6*D+135,20,amp,sig,3,1e-5,mixed,5,psi]
    Y=np.frombuffer(subprocess.check_output(['./pulse',*map(str,args)]),dtype=np.float64).reshape(-1,15)
    X=Y[:,:5]
    p,a=ph(X)
    n=np.arange(len(p));ea=peaks(X.mean(1)-1,-1);eb=peaks(Y[:,5:10].mean(1)-1,1)
    print(i,c,ea,eb,np.diff(p).min(),flush=True)
    if len(ea)!=3 or len(eb)!=3:return
    for mode in ['reference','local']:
        if mode=='reference':
            V=np.unwrap(Y[:,12:14],axis=0)/(2*np.pi)
            A=Y[:,10];B=Y[:,11]
        else:
            V=np.stack([p,np.unwrap(np.angle((Y[:,5:10]-1)@np.exp(-2j*np.pi*np.arange(5)*(1 if mixed else 2)/5)))/(2*np.pi)],axis=1)
            A=X.mean(1)-1;B=Y[:,5:10].mean(1)-1
        def event(s,u,t):
            k=peaks(s,u)
            L=(s[k]-s[k-1])/(t[k]-t[k-1]);R=(s[k+1]-s[k])/(t[k+1]-t[k])
            peak=.5*(t[k-1]+t[k])-L*(t[k+1]-t[k-1])/(2*(R-L))
            return k,np.interp(peak,t,n)
        ja,ta=event(A,-1,V[:,0]);jb,tb=event(B,1,V[:,1])
        for r in range(3):
            tx=np.interp(V[ja[r-1]+1 if r else 0,0]+1.3,V[:,0],n)
            ty=np.interp(V[jb[r]+1,1]+1.3,V[:,1],n)
            truth=np.mean(np.interp([tb[r],ty],n,p))
            lo,hi=np.interp([tx,ta[r]],n,p)
            frac=(np.interp(.5*(lo+hi),p,n)-tx)/(ta[r]-tx)
            for seed in range(5):
                rng=np.random.default_rng(702000+i*100+r*10+seed)
                u=int(tx)-2;v=int(ta[r])+3;m=(u+v)//2
                l,k=(4,12) if seed%2==0 else (12,4)
                fir=u+np.cumsum(rng.integers(1,l+1,v-u))
                las=m+np.cumsum(rng.integers(1,k+1,v-u))
                ix=np.r_[u,fir[fir<m],m,las[las<v],v]
                for noise in [0,1e-8]:
                    y=X[ix].copy()+rng.normal(0,noise,(len(ix),5))
                    z0=ph(X[:1]+rng.normal(0,noise,(1,5)))[1][0]
                    val,raw,count,f,rev=estimate(y,z0,lo,hi)
                    writer.writerow([i,mixed,mode,r+1,seed,noise,truth-val,truth-raw,truth-count,f-frac,rev])
with open('scores.csv','w') as f:
    writer=csv.writer(f);writer.writerow('case mixed mode exchange seed noise envelope raw count frac reversal'.split())
    for i,c in enumerate(cases):run(i,c);f.flush()

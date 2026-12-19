import numpy as np, csv
eps=.05
k=np.pi/2
def simulate(h,dt,law):
    N=(int(round(4/h)),5,10,5)
    V=np.indices(N);x,y,w,z=V
    def idx(x,y,w,z):return np.ravel_multi_index((x%N[0],y%5,w%10,z%5),N).ravel()
    nn=np.stack([idx(x+1,y,w,z),idx(x-1,y,w,z),idx(x,y+1,w,z+x),idx(x,y-1,w,z-x),idx(x,y,w+1,z),idx(x,y,w-1,z)])
    W=nn[-2:];a=5*h
    far=np.stack([idx(x+5,y,w,z),idx(x-5,y,w,z),idx(x,y+5,w,z),idx(x,y-5,w,z),idx(x,y,w+5,z),idx(x,y,w-5,z)])
    def M(t):return (6*t-t[nn].sum(0))/8
    def G(t):
        lap=(6*t-t[far].sum(0))/a**2
        return law[0]*lap+law[1]*lap[W].sum(0)
    def A(t):return -G(t)-.5*t*M(t*t)
    def energy(t,p):return .5*np.sum(p*p+t*G(t)+.25*t*t*M(t*t))
    masks=dict(uniform=np.ones(N),one=1-2*((x%5==0)&(y==0)&(w%5==0)&(z==0)),tilt=1-2*((z-3*x*y+w)%5==0),near=1-2*(w%5==1))
    ids=np.arange(np.prod(N)).reshape(N)
    ans={};drift=[]
    for name,S in masks.items():
        s=S.ravel()
        assert np.max(abs(A(s)))<1e-12
        tests={'wave':(1+eps*np.cos(k*x*h)).ravel()}
        if name in ['uniform','one']:
            for mode in range(3):
                f=np.ones_like(s,dtype=float);f[ids[5,0,mode,0]]+=eps
                tests[f'kick{mode}']=f
        for test,f in tests.items():
            # For compact kicks use the same unsigned impulse even on flipped backgrounds.
            if test=='wave':X=s*f
            else:X=s+f-1
            P=np.zeros_like(X);a0=A(X);R=[X[0]]
            raw=a0[0]
            E=energy(X,P)
            for j in range(round(.08/dt)):
                P+=.5*dt*a0
                X+=dt*P
                a0=A(X)
                P+=.5*dt*a0
                R.append(X[0])
            drift.append(abs(energy(X,P)/E-1))
            scale=(-1/(eps*s[0]* (2*np.sin(k*a/2)/a)**2) if test=='wave' else a*a/eps)
            for T in [.01,.02,.04]:
                i=round(T/dt)
                obs=scale*(16*(R[i]-R[0])-(R[2*i]-R[0]))/(6*T*T)
                ans[name,test,T]=[raw*scale,obs,scale]
    return ans,max(drift)
def speeds(u,o):
    diag=(u+o)/2
    off=(u-o)/4
    return diag+2*off*np.cos(2*np.pi*np.arange(3)/5)
if __name__=='__main__':
    rng=np.random.default_rng(573)
    with open('observations.csv','w') as out:
        writer=csv.writer(out);writer.writerow('h dt law mask test spacing raw estimate scale'.split())
        for h in [.2,.1]:
            for name,law in [('unit',(1.,0.)),('trace',(.75,0.)),('split',(.75,.125))]:
                target=speeds(sum([law[0],2*law[1]]),law[0]-2*law[1])
                for dt in [.0025,.00125]:
                    ans,drift=simulate(h,dt,law)
                    for tag,row in ans.items():writer.writerow([h,dt,name,*tag,*row])
                    for T in [.01,.02,.04]:
                        vals=[ans[q,'wave',T] for q in ['uniform','one','tilt','near']]
                        u,o,t,b=[r[1]for r in vals]
                        contrast=o-u
                        # offset referenced to unit cone. Wave response includes a common M contribution.
                        est=speeds(u,o)
                        pred=[law[0],law[1],0]
                        errors=[abs(ans[q,f'kick{i}',T][1]-pred[i])for i in range(3)for q in ['uniform','one']]
                        if T==.02:
                            print(h,dt,name,'R',np.round([u,o,t,b],7),'contrast',round(contrast,7),'kick err',max(errors),'energy',drift,flush=True)
                        assert abs(contrast+4*law[1])<.005 and max(errors)<.005
                        assert abs(t-o)<.005 and abs(b-law[0]-(u-sum([law[0],2*law[1]])))<.005
                        if dt==.00125 and T==.02:
                            # independent sensor noise on each of three displacement samples
                            for noise in [1e-8,1e-7,1e-6]:
                                d=rng.normal(0,noise,(4096,2,3))@np.array([-15,16,-1])/(6*T*T)*abs(vals[0][2])
                                noisy=d[:,1]-d[:,0]+contrast
                                print('noise',noise,'sd',np.std(noisy),'split count',sum(noisy<-.25))

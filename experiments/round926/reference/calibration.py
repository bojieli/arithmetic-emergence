from one import *
def test():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    Z=[donor(q)for q in 'lm']
    interp0=[CubicSpline(t,z)for z in Z]
    baseRef=calibration(Z)
    coarse=calibration([z[::2]for z in Z])
    rawref=calibration(Z,True)
    rng=np.random.default_rng(927)
    out=[]
    for j in range(100):
        ids=schedules('drop',rng,j)
        read=readings(ids,'l')
        v=schedules('drop',rng,j)
        sel=np.unique(np.concatenate(v))
        offset=np.r_[0,np.arange(1,721)-rng.uniform(.05,.95,720)]
        regular=t.astype(float);regular[1:]-=.5
        noise=[rng.normal(size=len(q[1]))for q in read]
        drifts=[s for s in [0,0,0,1]]
        control=dict(dense=baseRef,raw=rawref,stride2=coarse,drop=calibration([q[sel]for q in Z]),offset=calibration([p(regular)for p in interp0]),jitter=calibration([p(offset)for p in interp0]))
        for name,ref0 in control.items():
            q=solve1(read,ref0)
            out.append(dict(name=name,j=j,**score1(q,ids,targets)))
        for sigma in [1e-6,1e-5,1e-4,1e-3]:
            for method in ['drift','noise']:
                q=solve1([(r,w+sigma*(e if method=='noise' else (w-w[0])*d),s,y)for (r,w,s,y),e,d in zip(read,noise,drifts)],baseRef)
                out.append(dict(name=method+str(sigma),j=j,**score1(q,ids,targets)))
    for k in sorted(set(z['name']for z in out)):
        print(k,end=' ');show([z for z in out if z['name']==k])
    store('controls.csv',out)
if __name__=='__main__':test()

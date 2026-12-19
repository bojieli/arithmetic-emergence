from fit import *
def predict(y,x,beta):
    i,j=np.triu_indices(5 if len(beta)==15 else 6)
    c=(x[:,i]*x[:,j])@beta
    return cumulative_trapezoid(c,y,initial=0)
def check(hold,dt,size,model):
    rng=np.random.default_rng(1017)
    out=[];noise=[]
    b=np.load(model+'.npz')['beta']
    for q in 'lp':
        root='../../round1008/joint/'
        name=f'{hold}_{q}_{dt}.npz'
        f=np.load(root+name)
        a=f['0.0']
        if size<1:f=np.load(root+'half_'+name)
        p,m=f[str(size)],f[str(-size)]
        ref0=ref(a)
        y,x=record(a,p,m)
        e=(y-np.arange(y.shape[1]))*1.e6
        c=np.stack([predict(*z,b)for z in zip(y,x)])
        yp,xp=emit(p[:1500],ref0)
        assert np.max(abs(c[0,:1500]-predict(yp,xp,b)))<1.e-8
        assert np.min(np.diff(y-c/1e6,axis=1))>0
        print(model,hold,q,dt,size,'late observed even, predicted both, residual even',np.round([e[:,late].mean(),*c[:,late].mean(1),(e-c)[:,late].mean()],4))
        out.append([e,c])
        if dt==.0625 and size==1:
            for sigma in [1e-7,1e-6,1e-5]:
                for j in range(2):
                    tmp=np.array([(predict(y[j],x[j]+rng.normal(0,sigma,x[j].shape),b)-c[j])[late].mean()for _ in range(40)])
                    noise.append([sigma,tmp.mean(),rms(tmp)])
    for sigma in [1.e-7,1.e-6,1.e-5]:
        if noise:print('noise',sigma,'worst bias and RMS',abs(np.array(noise)[np.array(noise)[:,0]==sigma,1:]).max(0))
    for lo,hi in [(2096,2176),(1946,2026),(1800,1900),(155,1795)]:
        e,c=np.stack(out).transpose(1,0,2,3)[:,:,:,lo:hi+1]
        print('window',lo,'CV objective, even residual, odd leakage, raw even, raw signed, corrected signed',stats(e.mean(2),c.mean(2)).round(4),'even frame rms',round(rms(e.mean(1)),3),round(rms((e-c).mean(1)),3))
if __name__=='__main__':
    for model in ['shape','scalar']:
        for dt,size in [(.0625,1.),(.04,1.),(.0625,.5)]:
            for hold in ['loaded','stripped']:check(hold,dt,size,model)

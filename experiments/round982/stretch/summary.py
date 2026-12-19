from matched import *
def trial(h,s,delay=False):
    idx=np.arange(529+552*(3 if delay else s))
    shift=(3-s)*552 if delay else 0
    ss=3 if delay else s
    ref=load('l',ss,h)
    c=coord(ref['0.0'])
    mean=lambda z:z[-89:-8].mean(0)
    H,F=primitive(idx-shift,s)
    code=('late' if delay else 'base')+str(h)+'s'+str(s)
    results=[]
    for q in 'lmp':
        a=load(q,ss,h)['0.0']
        d=data(q,s) if delay and s<3 else load(q,s,h)
        p=phase(a,'project')
        cal={q:(p,np.column_stack([c,V.features(a)[:,1:]]))}
        b=emit(a,q,cal,coeff)
        def read(x):
            z=emit(x,q,cal,coeff)
            return (np.stack([CubicSpline(t,idx)(v) for t,v in zip(b.T,z.T)],1)-idx[:,None])*1e6
        def pair(x,y):
            A=read(x);B=read(y)
            e=mean(A+B)*.5;o=mean(A-B)*.5
            return np.array([*o,*e])
        row=pair(d['1.0'],d['-1.0'])
        results.append(row)
        print(code,q,'odd raw corr even raw corr',*np.round(row,4))
        if delay:
            maxerr=[]
            for k in (7,11,15):
                f=make_interp_spline(idx,a,k=k)
                v=pair(f(idx+E*H),f(idx-E*H))
                maxerr.append(v[[1,3]])
            print('warped k7 11 15 odd and even',np.round(np.array(maxerr).ravel(),5))
    rms=np.mean(np.array(results)**2,axis=0)**.5
    print(code,'rms',*np.round(rms,4),'per duration',*np.round(rms/s,4))
    return np.array(results)
if __name__=='__main__':
    for s in [1,2,3]:
        x=trial(1.,s)
        if s==1 or Path(f'states_{s}_pure_0.5_0.04.npz').exists():
            y=trial(.5,s)
            print('mesh max diff',np.round(np.max(abs(y-x),axis=0),5))
        if s==3 or Path(f'delayed_{s}_pure_1.0_0.04.npz').exists():
            trial(1.,s,True)

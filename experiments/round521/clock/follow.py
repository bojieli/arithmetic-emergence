from measure import *
for core in ['mixed','pure','weak']:
    sub=5 if core=='weak' else 4
    a=np.load(next(Path('../..').glob('round513/*/'+core+'_1_0.05_400_6500_0.npz')))['a']
    rest=load(core,'rest',sub)
    t=np.arange(200,2051)
    r=np.log(rest['amp'])
    T0,score=fit(t,r[t],1)
    print(core,'rest residual',T0,score(T0,True))
    for mode in (['kick','slow'] if sub==5 else ['kick','slow','boost']):
        data=load(core,mode,sub)
        m=measure(core,mode,sub)
        tf=np.arange(round(200*m['rf']),round(2050*m['rf'])+1)
        short,s=fit(tf,a[tf],1)
        y=np.log(data['amp'][t])
        T,sc=fit(t,y,1)
        print(mode,'raw',T,sc(T,True),'matchedT',short,'c',speed(m['v'],short/m['T']),'err if Trest+1',speed(m['v'],(periods[core]+1)/m['T'])-m['cr'])
        if mode=='boost':
            Z=np.stack([np.ones_like(t),t],axis=1)
            def err(Z):return np.linalg.norm(y-Z@np.linalg.lstsq(Z,y,rcond=None)[0])
            for k in [1,m['rf']]:
                X=np.column_stack([Z,np.interp(k*t,np.arange(len(r)),r)])
                print('template',k,1-(err(X)/err(Z))**2,np.linalg.lstsq(X,y,rcond=None)[0][-1])

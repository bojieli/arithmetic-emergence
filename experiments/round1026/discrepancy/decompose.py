from calc import *
def analyze(tag):
    q=dict(weak='l',mixed='m',pure='p')[tag]
    def read(f):return np.load(f'../../round{f}_{q}200_.04_1080_2.npy')[:220,0]
    iso=read(('863/third' if q=='p' else '860/memory')+'/isolated')
    plane=(read('938/triple/pair')+read('938/triple/inverse'))/2-iso
    def sphere(dt):
        s=np.load(f'../../round981/isotropic/states_{tag}_0.5_{dt}.npz')
        return ((s['1.0']+s['-1.0'])/2-s['0.0'])[:220]
    sph4=sphere(.04)
    sph2=sphere(.02)
    observed=plane-sph4
    ix=155+4*np.arange(1,17)
    hold=np.load(tag+'_cache.npz')
    v,D=hold['v'],hold['D']
    def proj(x):
        u=x[ix]
        Q=(u-v*((u*v).sum(1)/(v*v).sum(1))[:,None]).ravel()
        return Q-D@np.linalg.lstsq(D,Q,rcond=None)[0]
    n=np.linalg.norm
    def theory(folder,m):
        return np.load(f'../../round{folder}/fields_{tag}_{m}.npz')['y'][:220]*.0031655**2
    m04=theory('981/isotropic','0.5_0.04_1')
    p04=theory('976/stationary','0.5_0.04_4')
    p02=model(tag,.5,.02,4)[1]
    m02=model(tag,.5,.02,1)[1]
    def get(dr):return np.load(f'{tag}_{dr}_1.0_0.02.npz')['p']
    coarse=get(2.)
    mid=get(1.)
    fine=get(.5)
    err=observed-(p04-m04)
    parts={'axial mismatch':plane-coarse,'dr2 to 1':coarse-mid,'dr1 to .5':mid-fine,'fine mesh vs model':fine-p02,'dt in prediction':p02-p04,'sphere term':m04-sph4}
    assert np.max(abs(sum(parts.values())-err))<1e-18
    for mode,f in [('gross',lambda x:x[ix].ravel()), ('joint',proj)]:
        e=f(err)
        y=f(observed)
        print(tag,mode,'original mismatch',n(e)/n(y),'obs RMS',n(y)/np.sqrt(2000))
        for label,x in parts.items():
            z=f(x)
            print('%22s norm/obs %.6f signed share %.6f'%(label,n(z)/n(y),z@e/(e@e)))
        for label,x in [('matched dr2',coarse-sph2),('matched dr1',mid-sph2),('matched dr.5',fine-sph2),('corrected sphere',fine-m02)]:
            signal=f(x)
            predict=f(p02-m02)
            print('%22s RMS %.6g signal/obs %.5f model error %.5f'%(label,n(signal)/np.sqrt(2000),n(signal)/n(y),n(signal-predict)/n(signal)))
        for dr in (2.,1.,.5):
            shell=Path(f'{tag}_sphere_{dr}_1.0_0.02.npz')
            if shell.exists():
                x=get(dr)-np.load(shell)['p']
                signal=f(x)
                predict=f(p02-m02)
                print('same axial dr',dr,'RMS %.6g model error %.5f ratio %.5f'%(n(signal)/np.sqrt(2000),n(signal-predict)/n(signal),n(signal)/n(x[ix])))
        cpath=Path(f'{tag}_1.0_0.5_0.02.npz')
        if cpath.exists():
            pz=np.load(cpath)['p']
            extrap=(fine+(fine-mid)/15)+(pz-mid)*16/15
            print('z sensitivity',n(f(pz-mid))/n(y),'extrapolated diff rel predicted signal',n(f(extrap-p02))/n(f(p02-m02)))
        print('grid ratio',n(f(coarse-mid))/max(n(f(mid-fine)),1e-30))
analyze(sys.argv[1])

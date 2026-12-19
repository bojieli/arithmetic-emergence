from analyze import *
i=T[480:681]
def slope(x):return np.polyfit(i,x[i],1)[0]
def aligned(a):
    z=V.mode(a,2)
    z*=np.exp(-1j*phase(a,'project'))[:,None]
    return z/np.linalg.norm(z,axis=1)[:,None]
def overlap(a,b):return a[:-1].conj()*b[1:]
def decomp(z,a):
    p=phase(z,'project');r=phase(a,'project')
    y=aligned(a);d=aligned(z)-y
    g=overlap(y,y).sum(1)
    cross=(overlap(y,d)+overlap(d,y))/g[:,None]
    self0=overlap(d,d)/g[:,None]
    w=(cross+self0).sum(1)
    factor=np.ones_like(w)
    np.divide(np.log1p(w),w,out=factor,where=abs(w)>1e-12)
    assert np.max(abs(np.imag(w)))<.2
    def split(d):
        u=d.reshape(len(d),5,5)
        f=np.fft.fft2(u,axes=(1,2))/5
        mask=(np.arange(5)*5+np.arange(5)[:,None])!=0
        return np.stack([overlap(f[:,~mask],f[:,~mask]).sum(1),overlap(f[:,mask],f[:,mask]).sum(1)],1)/g[:,None]
    def power(d):
        return np.column_stack([overlap(d,d).sum(1)])/g[:,None]
    opp=((-np.arange(5))%5)
    tmp=d.reshape(len(d),5,5)
    even=.5*(d+tmp[:,opp][:,:,opp].reshape(d.shape))
    odd=d-even
    sep=np.column_stack([power(even),power(odd)])
    assert np.max(abs(sep.sum(1)-self0.sum(1)))<1e-10
    freq=np.fft.fft2(d.reshape(len(d),5,5),axes=(1,2)).reshape(len(d),25)/5
    fterm=overlap(freq,freq)/g[:,None]
    attr=np.imag(np.column_stack([cross.sum(1),self0.sum(1),sep,fterm])*factor[:,None])
    U=np.vstack([np.zeros(attr.shape[1]),attr.cumsum(0)])
    geo=np.sum(U[:,:2],1)
    np.testing.assert_allclose(geo,(V.phase(z)-p)-(V.phase(a)-r),rtol=0,atol=1e-9)
    w=CubicSpline(V.phase(a),T)
    projected=r+(p-r)
    trial=V.phase(a)+p-r
    alt=w(trial)-T
    full=w(V.phase(z))-T
    f=w(trial,1)
    np.divide(full-alt,geo,out=f,where=abs(geo)>1.e-8)
    parts=slope(U*f[:,None])*1e6
    assert abs(parts[:2].sum()-slope(full-alt)*1e6)<.0001
    print('full / projected same inverse / launch',np.round([slope(full)*1e6,slope(alt)*1e6,slope(launch(z,a))*1e6],4))
    print('cross self even self odd self',parts[:4].round(5),'self frequencies',parts[4:].reshape(5,5).round(3))
    print('RMS normalized deviations total, even, odd',np.round([np.linalg.norm(v[i])/len(i)**.5 for v in [d,even,odd]],6))
    return parts
def aperture(q):
    for j in range(3):
        res=[]
        for tag in ['rest','plus','minus']:
            a=np.loadtxt(str(stem(tag,q))+'.txt').reshape(721,2,3,10)[:,0,j]
            if tag=='rest':b=a;continue
            v=slope(demod(a[:,3]/c,a[:,6])[0]-demod(b[:,3]/c,b[:,6])[0])
            y=slope(CubicSpline(b[:,6],T)(a[:,6])-T)*1e6
            res.append([v,y,-1e6*v*v/(1+np.sqrt(1-v*v))])
        x,y=np.array(res)
        print('R',[28,36,42][j],'odd rate and even residual',np.round([(x[1]-y[1])/2,(x[1]+y[1]-x[2]-y[2])/2],4))
def run(q):
    print(q);aperture(q)
    a=load('rest',q)[:,1]
    for tag in ['plus','minus']:
        print(q,tag)
        decomp(load(tag,q)[:,1],a)
    print(q,'uniform R945 high')
    z=np.load(f'../../round945/impulse/high_{q}200_.04_720_2.npy')[:,1]
    decomp(z,iso(q,1)[:721])
if __name__=='__main__':
    for q in sys.argv[1]:run(q)

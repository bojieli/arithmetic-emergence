from analyze import *
from forecast import trajectory
def project(v):
    return v.reshape(len(v),25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
def phi(z):
    return np.r_[0.,np.cumsum(np.angle(np.sum(z[1:]*np.conj(z[:-1]),axis=1)))]
def obs(r):
    for b in ['l','m','p']:
        d={969:'walk',990:'offset',985:'finewalk'}[r]
        h='.02' if r==985 else '.04'
        root=Path(f'../../round{r}/{d}')
        def path(a):return root/f'{a}_{b}200_{h}_720_2'
        def rec(a):return np.loadtxt(str(path(a))+'.txt').reshape(721,2,3,10)[:,0,1]
        if not all(Path(str(path(a))+'.npy').exists() for a in ['rest','plus','minus']):continue
        z=rec('rest')
        cal=CubicSpline(z[:,6],t)
        for j,label in [(0,'fixed'),(1,'track')]:
            w=project(np.load(str(path('rest'))+'.npy')[:,j])
            cal=CubicSpline(phi(w),t)
            aa=[]
            for law in ['plus','minus']:
                s=load(r,law)
                if s is None:break
                v=project(np.load(str(path(law))+'.npy')[:,j])
                if j:
                    pos=rec(law)[:,3]
                    y=CubicSpline(q,s[:,:11],axis=1)
                    l=np.clip(np.searchsorted(q,pos)-1,0,len(q)-2)
                    a1,b1,d1,e1=y.c[:,l,t]
                    u=(pos-q[l])[:,None]
                    f=project(((a1*u+b1)*u+d1)*u+e1)
                else:f=project(s[:,5])
                rate=lambda z:1e6*fit(cal(phi(z))-t)
                raw=rate(v);ds=rate(w+f)-rate(w);rms=np.linalg.norm(f[period])/np.linalg.norm(v[period])
                aa.append([raw,ds,raw-rate(v-f),rms])
            if len(aa)==2:
                a,y=map(np.array,aa)
                print(r,b,label,'raw, synthetic rest plus free, removal from measured, norm fraction')
                print('odd',(a-y)*.5,'even',(a+y)*.5)
if __name__=='__main__':
    for r in [969,990,985]:obs(r)

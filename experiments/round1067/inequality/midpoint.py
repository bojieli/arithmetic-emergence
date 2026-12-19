from cone import *
from increments import rises
def fit(z):
    a,b=z.T
    l=np.max((-a/b)[b<0],initial=-np.inf)
    h=np.min((-a/b)[b>0],initial=np.inf)
    return np.array([l,h])
def split(n,e,q):
    w=Wave(n,e)
    T=w.times
    mid=w.W(450)
    # uncentered null means are constant in x at 450 by antisymmetry
    x=np.linspace(-450,450,900)
    assert np.max(abs(np.mean(w.W(450,x),axis=0)-np.mean(mid)))<1e-11
    limit=1e6*(np.mean(mid)-450)
    assert abs(limit*2-(np.mean(w.W(960))-960)*1e6)<1.e-6
    A=(read(n,e,q)-T[:,None])*1e6
    y=np.c_[A[:,0],(A[:,1]-A[:,0])/.046]
    after=830 if n!=1062 else 880
    u=A[450]-limit
    v=A[after:]-A[450]-limit
    print(n,e,q,'limit μtime',round(limit,6),'excess raw and corrected 1st,2nd mean,2nd peak,t',u.round(4),v[-81:].mean(0).round(4),v.max(0).round(4),after+v.argmax(0))
    for h in [1,15,31,63,81]:
        r=np.convolve(v[:,1],np.ones(h)/h,'valid')
        print('max corrected 2nd excess box',h,round(r.max(),4),after+r.argmax())
    z=np.array([y[450],y[-81:].mean(0)-y[450]])-[limit,0]
    a=np.vstack([z[0],y[after:]-y[450]-[limit,0]])
    print('necessary c interval 1st+mean',fit(z),'all late',fit(a))
    return z,a
if __name__=='__main__':
    for n in [947,1062,1066]:
        cases=[]
        for e in [.008,.004]:
            for q in 'lmp':
                try:cases.append(split(n,e,q))
                except FileNotFoundError:continue
        if cases:print(n,'aggregate necessary c intervals',*[fit(np.vstack(rows)) for rows in zip(*cases)])

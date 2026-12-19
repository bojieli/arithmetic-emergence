from derive import *
def sph(tag,T0,R,N,qorder,rest):
    path,field=pair(tag,220,1100,silent=True)
    t=np.asarray(T0)
    x,z,v,w=path(t)
    b=prof[tag[1]][0]
    _,r,I,q=prof[tag[0]]
    g=(r<=R)&(np.arange(len(r))%N==0)
    rw=r[g]
    weights=I[g]*rw**2
    weights[-1]*=.5
    weights/=weights.sum()
    cos,wt=roots_legendre(qorder)
    a=rw[:,None]*cos
    p=rw[:,None]*np.sqrt(1-cos**2)
    c=field(t,x,0)
    P=v if rest else v*0
    G=1/np.sqrt(1-P**2)
    a=a[None,:,:]*G[:,None,None]
    ap=a*P[:,None,None]
    def get(delta):
        return field(t+delta*G,x+P*G*delta,0)
    res=field(t[:,None,None]+ap,x[:,None,None]+a,p)
    avg=(res@(wt/2))@weights-c
    mom2=weights@rw**2
    mom4=weights@rw**4
    h=3
    d2=(get(-h)+get(h)-2*c)/h**2
    d4=(get(-2*h)-4*get(-h)+6*c-4*get(h)+get(2*h))/h**4
    est=mom2*(d2-h*h*d4/12)/6
    est4=mom4*d4/120
    static=(-b/np.sqrt((z-x)[:,None,None]**2-2*(z-x)[:,None,None]*a/G[:,None,None]+rw[None,:,None]**2)@(wt/2))@weights+b/(z-x)
    return np.stack([avg,est,est4,static])*1.e6
if __name__=='__main__':
    T=[600,800,1000,1100]
    for tag in ['aa','bb','ab','ba']:
        for frame in [False,True]:
            for R,N,o in [(80,8,12),(120,4,20),(140,2,32)]:
                s=sph(tag,T,R,N,o,frame)
                print('size',tag,frame,R,'actual,second,fourth,static ppm rows for t',T)
                print(s)

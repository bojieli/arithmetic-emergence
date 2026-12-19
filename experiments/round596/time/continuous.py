from alias import *
from scipy.interpolate import CubicSpline
class Free(Fit):
    def __init__(self):
        super().__init__()
        self.time=CubicSpline(np.arange(681),self.raw.transpose(1,0,2,3,4))
    def recover(self,x,idx=slice(None)):
        T=robust(self,x)
        start=T[5]-400
        trace=x[:,idx].ravel()
        def residual(p,lin=True,coeff=False):
            s,dr,D=p[:3]
            a=np.arange(361)-180
            series=self.time(start+s+180+(1+dr/180)*a)[:,:,idx]
            W=np.einsum('j,ij...->i...',self.weights(D),series).reshape(-1,15)
            if lin:m=np.linalg.lstsq(W,trace,rcond=None)[0]
            else:m=p[3]*self.feat(p[4:])
            return m if coeff else (W@m-trace)*1e7
        bounds=([-2,-2,250],[2,2,305])
        o=least_squares(residual,[0.,0.,T[0]],bounds=bounds,max_nfev=16)
        u,v=(T[1]+T[2])/2,(T[2]-T[1])/2
        p=np.r_[o.x,T[6],u.real,u.imag,v.real,v.imag]
        o=least_squares(lambda p:residual(p,False),p,max_nfev=16)
        s,dr,D,g=o.x[:4]
        u,v=complex(*o.x[4:6]),complex(*o.x[6:])
        c=self.weights(D)@self.rate
        return start+s-dr,dr/180,D,g,u-v,u+v,c@self.feat(o.x[4:])[:5]
if __name__=='__main__':
 c=Free()
 folder=Path('../../round590/compact')
 cases=json.load(open(folder/'sealed.json'))['cases']
 data=np.load(folder/'blind.npz')['raw']
 for i,p in enumerate(cases):
    D=p['distance'];L,R=[complex(*p[k]) for k in ('left','right')]
    for t,w in [(60.1,0),(11.46,.001),(109.77,-.002)]:
        x=CubicSpline(np.arange(681),data[...,i])(t+(1+w)*np.arange(361))
        for k,r in enumerate((slice(None),1)):
            T,W,d,g,l,h,y=c.recover(x,r)
            print(i,k,t,w,T-t,(W-w)*1e6,d-D,g-1,max(abs(l-L),abs(h-R)),y,flush=True)

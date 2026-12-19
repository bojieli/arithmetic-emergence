from scalar import *
from scipy.signal import savgol_filter
def along(n,w):
    g,k,*_=train()
    shift=predict(.026*qstep(450)-.009*qstep(660),g,k)
    def one(s):
        xx=record(n,'plus' if s==1 else 'minus')-record(998,'rest')
        smooth=lambda z:savgol_filter(z,w,4)
        v=lambda z:savgol_filter(z,w,4,deriv=1)
        a=record(998,'rest')
        def calc(new):
            x=xx+(s*shift if new else 0)
            m=field(new,s)
            ext=interp(m[:,:11],c*smooth(x+a))
            u=v(x+a);r=v(a)
            ratio=np.sqrt((1-u*u)/(1-r*r))
            avg=lambda q:cum(q,initial=0)[880:].mean()*1e6
            return np.r_[avg(ext),avg(ratio-1),avg((1+ext)*ratio-1)]
        p,q=calc(False),calc(True)
        return np.r_[p,q,q-p]
    p,q=one(1),one(-1)
    print('width',w,'rows + − odd even; scalar,lab,total then corrected and difference')
    print(np.array([p,q,.5*(p-q),.5*(p+q)]))
if __name__=='__main__':
    np.set_printoptions(precision=4,linewidth=150,suppress=True)
    for w in [41,65,101]:along(1006,w)

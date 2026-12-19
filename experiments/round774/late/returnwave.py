"""Optional point-source retarded-force sensitivity at equal masses."""
from fit import *
from scipy.special import ndtr
def test(D,width):
    _,y,Y,phi,a,_,_,G=next(records(769,'.04',D,36))
    t=np.arange(len(y))
    tau=D/c
    def rise(t):return ndtr((t-tau)/width)
    def impulse(t):return np.exp(-.5*((t-tau)/width)**2)/(np.sqrt(2*np.pi)*width)
    # smooth front, half closure from each body
    x=np.zeros_like(y)
    for j in range(6):
        ac=a/2*((D/(D-2*x))**2*rise(t)+tau*impulse(t))
        v=integral(ac)
        x=integral(v)
    R=D-2*x
    for j in range(7):
        tr=t-R/c
        R=D-x-np.interp(tr,t,x,left=0)
    beta=np.interp(tr,t,v,left=0)/c
    acc=np.interp(tr,t,ac,left=0)
    ret=a*(D/R)**2*np.sqrt(1-beta**2)/(1-beta)**2*(1+acc*R/(c*c*(1-beta**2)))
    z=a*(D/(D-2*x))**2
    for start in [560,600]:
        fit=reg(t,phi,start,760,'p2')
        def re(f):return fit(integral(integral(f)))[0]
        print(D,width,start,fmt(100*re(a*tau*impulse(t))/a,100*(re(ret)/re(z)-1),100*(fit(y)[0]/re(ret)-1)))
if __name__=='__main__':
 print('D width start impulsePct returnChangePct obsResidualPct')
 for d in range(200,321,20):
    for w in [18.52,30,45]:test(d,w)

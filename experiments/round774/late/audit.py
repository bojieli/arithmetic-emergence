from fit import *
from scipy.ndimage import gaussian_filter1d
def test(r,h,D,R,lo,hi):
 for label,y,Y,phi,a,probe,f,G in records(r,h,D,R):
    t=np.arange(len(y))
    score=reg(t,phi,lo,hi,'p2')
    val,v,err=score(y)
    point=pos_model(t,D,G)
    def acc(x):return score(integral(integral(x)))[0]
    C=(D/(D-Y))**2
    pred=acc(a*(D/(D-point))**2)
    empty=acc(C*probe) if probe is not None else 0
    aa=reg(t,phi,lo+20,hi-20,'bare')(gaussian_filter1d(y,5))[0]
    ab=reg(t,phi,lo+20,hi-20,'p2')(y)[0]
    def f(mode):return reg(t,phi,lo,hi,mode)(y)
    yield [r,h,D,R,lo,hi,label,*[1e6*z for z in [val,pred,empty]],100*(val/pred-1),100*(val/empty-1) if empty else 0,100*(aa-ab)/pred,*[100*(f(z)[0]-val)/pred for z in ('bare','i0','i2','u2')],f('i0')[2],err,v,score(point*a*D**2/G)[1]]
def show(*args):
 for row in test(*args):print(*row[:7],fmt(*row[7:]))
print('r h D R lo hi who acc pred empty errPred errEmpty dGaussian dBare dI0 dI2 dU2 rmsI0 rmsP2 v vPred')
for h in ['.04','.08']:
 for D in range(200,321,20):
    tau=round(D/c)
    for lo,hi in [(560,760),(600,760),(tau+125,tau+305),(tau+180,tau+305)]:
        for R in [36,28,42]:show(769,h,D,R,lo,hi)
    if D<=240 and D!=220:
        for lo in [480,520,540,560]:
            for R in [36,28,42]:
                for r in [766,767]:show(r,h,D,R,lo,720)
print('rolling')
for D in range(200,321,20):
 for lo in range(380,651,30):
    show(769,'.04',D,36,lo,lo+110)
print('R766-R769 closure max, R766 final, R766 smooth endpoint, end v, late u2 acceleration')
for h in ['.04','.08']:
 for D in [200,240]:
    _,y,Y,phi,*_=next(records(766,h,D,36));_,y2,*_=next(records(769,h,D,36))
    x=(np.arange(721)-720)/100
    Q=np.stack([np.ones_like(x),x,x*x,x**3]+[m*x**j for j in range(3) for m in (np.cos(.814*np.arange(721)),np.sin(.814*np.arange(721)))],axis=1)
    for n in [101,161,201]:
        b=np.linalg.lstsq(Q[-n:],y[-n:],rcond=None)[0]
        print(h,D,n,fmt(np.max(abs(y-y2[:721])),y[-1],b[0],b[1]/100,reg(np.arange(721),phi,520,720,'u2')(y)[0]*1e6))

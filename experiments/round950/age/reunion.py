from ages import *
sys.path.insert(0,'../../round947/reunion')
import point
def truth(e):
    def rhs(t,state):
        x,v,_=state
        b,g,p=e*point.field(t,x)
        return [v,-(1-v*v)*(g+v*p)/(1+b),(1+b)*np.sqrt(1-v*v)-1]
    t=np.arange(961)
    sol=solve_ivp(rhs,[0,960],np.zeros(3),t_eval=t,rtol=1e-11,atol=1e-14,max_step=1)
    assert sol.success
    a=sol.y[2]*1e6
    assert abs(a[-1]-point.predict(e,1)[-1])<1e-5
    return a
def summary(age,y):
    assert age.shape==(961,2) and np.isfinite(age).all()
    gain=age[880:].mean(0)
    print('pre max',np.max(abs(age[:181]),axis=0),'age and point at edges',np.round(np.c_[age,y][[300,510,720,960]],3))
    print('mean gain',gain,'fraction of point',gain/y[-1],'rate 800–960',np.polyfit(np.arange(800,961),age[800:],1)[0])
    return gain
def main(test=False):
    full={}
    for strength,e in [('low',.004),('high',.008)]:
        y=truth(e)
        print(strength,'point at 960',y[-1])
        for site in [1,0]:
            vals=[]
            for q in 'lmp':
                if test:
                    from scipy.interpolate import make_interp_spline
                    t=np.arange(961)
                    x=make_interp_spline(np.arange(1081),iso(q,site),k=7)(t+y*1e-6)
                    age=read_age(x,q,site)
                else:
                    try:age=load('947/reunion/'+strength,q,960,site)
                    except FileNotFoundError as ex:
                        print('pending',ex.filename)
                        continue
                print(strength,site,q,'R941 raw and corrected, microtime and ppm')
                vals.append(summary(age,y))
            if len(vals)==3:
                vals=np.array(vals)
                frac=vals/y[-1]
                passed=(np.max(abs(frac-1),axis=0)<.15)&(np.ptp(frac,axis=0)<.10)
                print(strength,site,'max relative error, spread, pass',np.max(abs(frac-1),axis=0),np.ptp(frac,axis=0),passed)
                if test:assert np.all(passed)
                full[strength,site]=vals
    for site in [1,0]:
        if all((name,site)in full for name in ['high','low']):
            print('high / low',site,full['high',site]/full['low',site])
if __name__=='__main__':main('--test' in sys.argv[1:])

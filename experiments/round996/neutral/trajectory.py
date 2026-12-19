from forecast import *
def path(m,dx=2):
    # Over-interpolate free fields to local value and derivative using fixed probe strides.
    S=np.array([5-2,5-1,5,5+1,5+2])
    S=[np.nonzero(q==i)[0][0] for i in [-2*dx,-dx,0,dx,2*dx]]
    d=m[:,S]
    coeff=np.polynomial.polynomial.polyfit(q[S],d.T,4)
    a=CubicSpline(np.arange(len(d)),coeff.T)
    def rhs(t,y):
        z,v,_,_=y
        u=a(t)
        g=np.array([1,z,z*z,z**3,z**4])
        val=u@g
        slope=u[1:]@np.array([1.,2*z,3*z*z,4*z**3])*c
        time=a(t,1)@g
        return c*v,-(1-v*v)*(slope+v*time)/(1+val),(1+val)*np.sqrt(1-v*v)-1,val
    T=len(m)-1
    a1=solve_ivp(rhs,[0,T],np.zeros(4),rtol=2e-10,atol=1e-14,max_step=.25,dense_output=True)
    assert a1.success
    y=a1.sol(np.arange(T+1))
    test=np.arange(880,961) if T==960 else period
    avg=lambda u:np.mean(u[test])*1e6
    fit=lambda u:np.polyfit(test,u[test],1)[0]
    return np.array([y[0,450]/c,y[0,test[-1]]/c,fit(y[0]/c),y[1,test[-1]],fit(y[2])*1e6,avg(y[2]),y[2,test[-1]]*1e6,avg(y[3])])
if __name__=='__main__':
 np.set_printoptions(precision=9,linewidth=250)
 print('x450,xend,slope v,vend,age slope ppm,mean microtime,end microtime,scalar only')
 for r in [969,990,985,998]:
    T=960 if r==998 else 720
    files=[Path(str(r)+sign+'.dat') for sign in ['plus','minus']]
    if not all(a.exists() and a.stat().st_size==13*125*8*(T+1) for a in files):continue
    for d in [2,4,8]:
        a,b=[path(np.fromfile(f).reshape(-1,13,125).mean(2),d) for f in files]
        print(r,d,'odd',.5*(a-b),'even',.5*(a+b),flush=True)

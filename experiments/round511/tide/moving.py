from quad import *
def run_moving(r,t,D,ell,double):
    Q=B+(A/4 if double==2 else A)
    sol=solve_ivp(lambda t,y:(y[1],-Q/y[0]**2),(0,1100),[D,0.],rtol=1e-12,atol=1e-13,dense_output=True)
    R=sol.sol(t)[0][:,None]
    return -double*A*(np.minimum(r,R)/np.maximum(r,R))**ell/np.maximum(r,R)
def run_static(r,t,D,ell,double):
    return np.broadcast_to(-double*A*(np.minimum(r,D)/np.maximum(r,D))**ell/np.maximum(r,D),(len(t),len(r)))
if __name__=='__main__':
    for D in [220,260]:
        for ell in [2,4,6]:
            for drive,roll,factor in [(run_static,False,2),(run_moving,False,2),(run_moving,True,2),(run_moving,False,1)]:
                print('case',D,ell,drive.__name__,roll,factor)
                test(D,2,.1,1200,drive,ell,roll,factor)

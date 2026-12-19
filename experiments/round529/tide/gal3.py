from moving import *
from scipy.special import eval_legendre
def calc(D=220,h=2,dt=.05,M=2,strengths=(1,),outer=False,shell=False,uniform=False):
    r=h*np.arange(round(1160/h)+2);t=dt*np.arange(round(1100/dt)+1)
    scale=1-2*A/D
    g=r*scale
    U=X(g.clip(max=X.x[-1]))*scale
    V=P(g.clip(max=X.x[-1]))*scale**2
    m=g>X.x[-1]
    U[m]=-B/r[m,None,None];V[m]=0
    x,w=np.polynomial.legendre.leggauss(4*(M-1)+1)
    ell=np.arange(M)*2
    mat=eval_legendre(ell[None,:],x[:,None])[len(x)//2:]
    w=w[len(x)//2:].copy();w[0]/=2
    mat2=mat*w[:,None]*(2*ell[None,:]+1)
    assert np.allclose(mat.T@mat2,np.eye(M))
    init=mat.tobytes()+mat2.tobytes()+(np.array([U,V])*r[None,:,None,None]).tobytes()
    wave=np.empty((len(t),len(r),M))
    wave[:,:,0]=0. if uniform else inc(D,r,t,0)[0]
    if outer:
        Q=B+A/4
        sol=solve_ivp(lambda t,y:(y[1],-Q/y[0]**2),(0,1100),[D,0.],rtol=1e-12,atol=1e-13,dense_output=True)
        R=sol.sol(t)[0][:,None]
        wave[:,:,0]+=2*A*(1/R-1/np.maximum(r,R))
    for i in range(1,M):wave[:,:,i]=run_moving(r,t,D,2*i,2)
    out={}
    for factor in strengths:
        buf=wave.copy();buf[:,:,1:]*=factor
        y=np.frombuffer(subprocess.check_output(['./mirror2',str(h),str(dt),str(scale),str(M)],input=init+buf.tobytes())).reshape(1101,-1)
        if h==2:
            if shell and M>1:
                obs=y[:,18:].reshape(1101,3,M,5)@np.exp(4j*np.pi*np.arange(5)/5)
                np.savez_compressed(f"mirror_{D}_{A:.6f}_{M}_{h}_{dt}.npz",z=obs,ell=ell)
            if shell:return y[:,:13], y[:,13:18]@np.exp(4j*np.pi*np.arange(5)/5)
            y=y[:,13:]
        y=y.reshape(1101,-1,5)
        z=y@np.exp(4j*np.pi*np.arange(5)/5)
        out[factor]=z[:,0]
        if M>1 and factor==1:
            np.savez_compressed(f'gal_{A:.5f}_{D}_{h}_{dt}_{M}_{outer}.npz',z=z)
    return out
def series(D=220,h=2,dt=.05,outer=False):
    T=np.arange(1101)
    def slope(a):return np.polyfit(T[900:],a[900:],1)[0]
    ref=calc(D,h,dt,1,outer=outer)[1]
    rate=slope(np.unwrap(np.angle(ref)))
    for M in [2,3,4]:
        out=calc(D,h,dt,M,(1,-1,.5,-.5) if M==2 and D==220 and not outer else (1,),outer)
        for f,z in out.items():
            print('D h dt M outer factor ppm',D,h,dt,M,outer,f,slope(np.angle(z/ref))/rate*1e6,flush=True)
if __name__=='__main__':
    series()
    series(260)
    series(220,outer=True)

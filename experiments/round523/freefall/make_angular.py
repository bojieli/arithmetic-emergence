from pathlib import Path
s=Path('../../round512/mirror/angular.cu').read_text().replace('l=int(72/h)','l=int(116/h)')
Path('angular.cu').write_text(s)
s=Path('run.py').read_text()
s=s[:s.index('def jobs')]+'''def jobs():
 for tag,D in [('a',220),('a',300),('c',220),('d',300)]:
    yield (tag,D,0,'reverse',2,.05,1100)
 for tag,D in [('a',220),('d',300)]:
    yield (tag,D,0,'uniform',2,.05,1100)
''' +s[s.index('def run('):]
s=s.replace("'./evolve'","'./angular'")
s=s[:s.index(' shell=raw')]+''' from scipy.ndimage import map_coordinates,spline_filter1d
 from scipy.special import roots_legendre,eval_legendre
 from scipy.integrate import solve_ivp,cumulative_trapezoid
 hist=np.load(name(job))
 w=raw[nout:].reshape(T+1,int(72/h)+1,2*int(116/h)+1,5)@np.exp(4j*np.pi*np.arange(5)/5)
 if kind=='reverse':w=w.conj()
 timegrid=np.arange(T+1)
 t=np.arange(400,1081)
 cx=hist['x'][t,None,None]
 v=hist['v'][t,None,None]
 gamma=(1-v*v)**(-.5)
 d,ddot=solve_ivp(lambda t,y:[y[1],-(A+B)/y[0]**2],(0,T),[D,0],t_eval=t,atol=1e-13,rtol=1e-12).y
 g=(A/d**2/(1-A/d))[:,None,None] if kind=='reverse' else cx*0
 H=g*ddot[:,None,None]
 # Remove common time phase before cubic interpolation. Restore at the event.
 rate=(hist['phi'][-1]-hist['phi'][0])/T
 w*=np.exp(-1j*rate*timegrid)[:,None,None]
 S=np.concatenate([w[:,6:0:-1,:],w],axis=1)
 R=np.array([20.,40.,60.])[:,None]
 out=dict(t=t,x=cx.ravel(),v=v.ravel(),g=g.ravel(),H=H.ravel())
 def filt(M):
    for axis in (1,2,0):M=spline_filter1d(M,axis=axis,order=3)
    return M
 S=filt(S.real)+1j*filt(S.imag)
 for N in [32,64]:
    u,weights=roots_legendre(N)
    for mode in ('lab','boost','map'):
        gv=g if mode=='map' else 0
        Ht=H if mode=='map' else 0
        va=v if mode!='lab' else v*0
        ga=gamma if mode!='lab' else v*0+1
        z=R*u*(1-gv*R*u)+gv*R**2/2
        Y=6+R*np.sqrt(1-u*u)*(1-gv*R*u)/h
        Z=(cx+ga*(z-va*Ht*R**2/2))/h+S.shape[-1]//2
        tt=t[:,None,None]+ga*(va*z-Ht*R**2/2)
        assert tt.min()>=0 and tt.max()<=T and Z.min()>4 and Z.max()<S.shape[2]-4
        coord=np.array(np.broadcast_arrays(tt,Y,Z))
        obs=map_coordinates(S,coord,order=3,prefilter=False)*np.exp(1j*rate*tt)/(1+gv*R*u)
        for ell in range(7):
            out[f'{mode}_{N}_{ell}']=obs@(weights*eval_legendre(ell,u)*(ell+.5))
 np.savez_compressed('w_'+name(job),**out)
if __name__=='__main__':
 for job in jobs():
    if Path('w_'+name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
'''
Path('angular.py').write_text(s)

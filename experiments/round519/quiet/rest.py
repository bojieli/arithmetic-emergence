from fit import *
import subprocess
from scipy.interpolate import CubicSpline
def evolve(w,eps,amp):
 d=np.load(f'native_{w}_4.npz')
 X=np.stack([d['X']-1,d['P']],axis=0)
 r=d['r'];f=CubicSpline(r,X,axis=1)
 x=f(np.arange(601));dx=f(np.arange(601),1)
 a=-1.5*x-dx*np.arange(601)[None,:,None,None]
 x+=eps*(a-a.mean(axis=3,keepdims=True))
 raw=subprocess.check_output(['./rest','1','.05','2100',str(amp),'90'],input=x.tobytes())
 return np.frombuffer(raw,dtype=float).reshape(-1,5)@np.exp(4j*np.pi*np.arange(5)/5)
if __name__=='__main__':
 for w in [.394591845,.407]:
    save={}
    for key in ['size','pulse']:
        ep=.001 if key=='size' else .0003
        m=np.array([evolve(w,sign*ep if key=='size' else 0,sign*ep if key=='pulse' else 0) for sign in [-1,1]])
        a=np.log(abs(m[1]/m[0]))/(2*ep)
        p=np.unwrap(np.angle(m[1]/m[0]))/(2*ep)
        for q in [a,p]:print(w,key,fit(q[::2],400,4200),flush=True)
        save[key]=m
    np.savez_compressed(f'cal{w}.npz',**save)

import numpy as np
from scipy.optimize import minimize_scalar
from pathlib import Path
import sys
targets={key:np.array(vals,float) for key,*vals in [x.split() for x in open('forecast.txt').read().splitlines()[1:]]}
def identify(x,t,w,window):
 def projection(w):return (window*np.exp(1j*w*t))@x
 def fun(dw):return -abs(projection(w+dw))
 ww=np.linspace(-.00025,.00025,101);j=np.argmin([fun(d) for d in ww])
 return w+minimize_scalar(fun,bounds=(ww[j]-6e-6,ww[j]+6e-6),method='bounded',options={'xatol':1e-13}).x
def measure(x,target,dt):
 t=np.arange(len(x))*10.;t-=t.mean()
 w=target[0]
 win=np.hanning(len(x));win/=win.sum()
 wc=identify(x[:,3],t,w,win)
 f=np.array([identify(x[:,j],t,2*w-target[j],win) for j in [1,2]])
 om=2*wc-f
 def project(nu,data,single):
  E=np.exp(-1j*t[:,None]*nu)
  E1=E.conj().T*win
  y=E1@data
  return y if single else np.linalg.solve(E1@E,y)
 def lines(omega,single=False):
  c=project(2*wc-omega,x,single)
  g0=project(-omega,x[:,52:100],single)
  g1=project(-omega-wc,x[:,52:100],single)
  return np.stack([c,np.pad(g0,((0,0),(52,48))),np.pad(g1,((0,0),(52,48)))],axis=1)
 # rigid shift of outgoing lines only, simulating uncertain demodulation
 y=lines(om)
 outputs=[y,lines(om,True)]
 for pred in (om+2e-6,om-2e-6,target[1:3],target[1:3]-np.mean(target[1:3]-om)):
  z=lines(pred);z[:,0]=y[:,0];outputs.append(z)
 return np.r_[wc,om],np.stack(outputs)
def archive(name):
 key,dt=Path(name).stem.split('_')
 n=Path(name).stat().st_size//(148*16)
 if n<20000:return
 x=np.memmap(name,dtype=complex,mode='r',shape=(n,148));ans={}
 windows=[(100000,500000),(100000,300000),(300000,500000)] if n==50000 else [(20000,200000)]
 for i,(l,r) in enumerate(windows):
  ans['w'+str(i)],ans['z'+str(i)]=measure(x[l//10:r//10],targets[key],float(dt))
 ans['windows']=windows
 np.savez_compressed(Path(name).stem+'.npz',**ans)
if __name__=='__main__':
 for p in sys.argv[1:]:archive(p)

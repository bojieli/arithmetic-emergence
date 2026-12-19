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
def measure(a,key,dt,start,end):
 w,branch,omega,*expected=targets[key]
 t=np.arange(len(a))*10
 valid=(t>=start)&(t<end);x=a[valid];t=t[valid].astype(float);t-=t.mean()
 win=np.hanning(len(t));win/=win.sum()
 f=identify(x[:,int(branch)],t,2*w-omega,win)
 wc=identify(x[:,3],t,w,win);om=2*wc-f
 def project(b,nu):return (win*np.exp(1j*nu*t))@b
 c=project(x[:,:52],f)
 purity=abs(c[int(branch)])**2/np.sum(abs(c[:3])**2)
 action=np.sum(abs(c[4:])**2)*5*np.sin(f*dt)/dt
 def flux(vals,nu,mass):
  g=project(vals.reshape(len(t),-1),nu).reshape(-1,4)
  # links crossing interface between middle sites
  F=(16*np.vdot(g[:,1],g[:,2])-np.vdot(g[:,0],g[:,2])-np.vdot(g[:,1],g[:,3])).imag/12
  # local inward/outward decomposition, neglect 1/r shift for this diagnostic
  k=np.sign(nu)*np.sqrt((2*np.sin(nu*dt/2)/dt)**2-mass**2)
  out=np.exp(1j*k*np.arange(4))
  b=np.linalg.lstsq(np.stack([out,out.conj()],axis=1),g.T,rcond=None)[0]
  return -F/(2*action),np.linalg.norm(b[1])/np.linalg.norm(b[0])
 result=[]
 for i in (52,76):
  g0,q0=flux(x[:,i:i+4],-om,0)
  g1,q1=flux(x[:,i+4:i+24],-wc-om,.41562693778)
  result.extend([g0,g1,g0+g1,q0,q1])
 y=np.array([wc,om,purity,action,*result])
 return y
def score(path):
 key,dt=Path(path).stem.split('_');dt=float(dt)
 a=np.memmap(path,dtype=complex,mode='r',shape=(Path(path).stat().st_size//1600,100))
 L=len(a)*10
 print(path,'T',L,'w Ω purity action [g0 g-1 sum in0 in-1] at R280 then R360')
 for start,end in [(100000,300000),(100000,200000),(200000,300000),(20000,100000),(5000,20000)]:
  if L<end:continue
  y=measure(a,key,dt,start,end)
  print(start,end,*['%.8g'%z for z in y])
if __name__=='__main__':
 for p in sys.argv[1:]: score(p)

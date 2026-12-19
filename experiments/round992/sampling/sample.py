import sys,numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline,make_interp_spline
sys.path.insert(0,'../../round943/center')
from estimate import phase,mode,c
from demod import demod
t=np.arange(721)
u=t[480:681]
def corrector(folder,h,origin):
 table=np.load(folder/'walk.npz')
 half=int(np.ceil((1.45*720+178)/h))+4
 seq=table['v'][origin-half:origin+half+1]
 d=table['T'][seq]
 chi=np.zeros_like(d)
 chi[1:]=np.cumsum(c*c/d[:-1]-1,axis=0)
 chi-=chi.mean(0)
 def read(x):
  z=x/h
  i=np.floor(z).astype(int)
  k=i[:,None]+np.arange(-2,4)
  w=np.array([np.prod((z[:,None]-np.delete(k,j,axis=1))/(k[:,j,None]-np.delete(k,j,axis=1)),axis=1) for j in range(6)]).T
  return h/c*np.einsum('ij,ijk->ik',w,chi[k+half-round(100/h)])
 return read
def ph(a,kind):
 z=mode(a)
 if kind==0:return phase(z)
 return np.unwrap(np.angle(z@z[0].conj()))
def rate(x):return np.polyfit(u,x[u],1)[0]*1e6
def measure(folder,h,origin,q):
 read=corrector(folder,h,origin)
 def load(tag):
  f=folder/f'{tag}_{q}200_{str(h)[1:]}_720_2'
  z=np.loadtxt(str(f)+'.txt').reshape(-1,2,3,10)[:,0,1]
  return np.load(str(f)+'.npy')[:,1],z[:,3]
 b,rest=load('rest')
 for k in [7,3]:
  def der(x):return make_interp_spline(t,x,k=k)(t,1)
  rows=[]
  for name,s in [('plus',1),('minus',-1)]:
   a,x=load(name)
   g=np.clip((t-225)/150,0,1)
   v=.008*s*g**3*(10+g*(-15+6*g))
   delta=-read(x)*v[:,None]
   simulated=b+delta*der(b)
   adjusted=a-delta*der(a)
   out=[]
   for kind in [0,1]:
    base=CubicSpline(ph(b,kind),t,extrapolate=False)
    pred=rate(base(ph(simulated,kind))-t)
    speed=np.polyfit(u,(demod(x/c,ph(a,0))[0]-demod(rest/c,ph(b,0))[0])[u],1)[0]
    target=-1e6*speed**2/(1+np.sqrt(1-speed**2))
    out.extend([rate(base(ph(y,kind))-t)-target for y in [a,adjusted]]+[pred])
   rows.append(out)
  r=np.array(rows)
  print(q,k,'even, odd residuals (observed, adjusted, predicted artifact) overlap then projection')
  print(np.round(np.array([r.mean(0),(r[0]-r[1])/2]),4))
if __name__=='__main__':
 for d,h,o in [('969/walk',.04,35000),('990/offset',.04,67500),('985/finewalk',.02,70000)]:
  f=Path('../../round'+d)
  for q in 'lmp':
   if all((f/f'{tag}_{q}200_{str(h)[1:]}_720_2.txt').exists() for tag in ['rest','plus','minus']):
    print(d,q);measure(f,h,o,q)

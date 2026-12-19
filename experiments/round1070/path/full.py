import sys
sys.path.insert(0,'../../round1058/action')
from test import *
sys.path.insert(0,'../../round1030/moving')
from apply import record
from functools import lru_cache
@lru_cache(None)
def signals(n,q,e,j):
 folder,T,d={945:('impulse',720,150),947:('reunion',960,120),970:('coast',1080,150),1062:('bound',960,200),1066:('sharp',960,60)}[n]
 ref='863/third' if q=='p' else '860/memory'
 f=f'../../round{n}/{folder}/{"high" if e==.008 else "low"}_{q}200_.04_{T}_2'
 a=np.load(f'../../round{ref}/isolated_{q}200_.04_1080_2.npy')[:,1]
 z=np.load(f+'.npy')[:,1]
 t=np.arange(T+1)
 y,H,_=record(a,z,np.zeros(len(t)),t)
 u=np.loadtxt(f+'.txt').reshape(-1,2,3,10)[:,0,j]
 x=trend(u[:,3]/c,u[:,6])
 terms=[(240,1),(450,-2),(660,1)] if T==960 else [(300,1)]
 def F(t):
  z=0
  for tau,w in terms:
   s=np.clip(.5+(t-tau)/d,0,1)
   z+=w*s**3*(10-15*s+6*s*s)
  return z
 b=e/2*(F(t-x)-F(t+x))
 ramp=np.any([abs(t-tau)<=d/2 for tau,w in terms],0)
 use=(t>=terms[0][0]-d/2)&(t<window(T).stop)
 assert np.all(np.diff((y+.046*H[:,2])[use])>0)
 return t,y-t,H[:,2],x,b,use,ramp
def score(n,q,e=.008,j=1,w=45):
 t,y,h,x,b,use,ramp=signals(n,q,e,j)
 v=savgol_filter(x,w,4,deriv=1)
 A=integ((1+b)*np.sqrt(1-v*v)-1,initial=0)
 D=y-A
 peak=np.max(abs(A[use]))
 def rms(a):return np.sqrt(np.mean(a*a))
 def f(k):
  z=100*(D+k*h)/peak
  return np.array([rms(z[use]),np.max(abs(z[use])),rms(z[ramp]),t[use][abs(z[use]).argmax()]])
 B=h[use];k=-D[use]@B/(B@B)
 radius=peak**2*.01**2-rms((D+k*h)[use])**2
 dr=np.sqrt(radius)/rms(B) if radius>=0 else -np.inf
 return np.r_[peak*1e6,f(0),f(.046),k,f(k)[0],k-dr,k+dr]
if __name__=='__main__':
 for j,w in [(1,45),(1,21),(1,65),(0,45),(2,45)]:
  rows=[]
  print('aperture',j,'derivative',w,'peak microtime, raw/fixed (rms peak ramp % and worst time), optimal c and rms %, feasible')
  for n in [945,947,970,1062,1066]:
   for e in ([.008,.004] if n in (945,947) else [.008]):
    for q in 'lmp':
     try:r=score(n,q,e,j,w)
     except FileNotFoundError:continue
     print(n,e,q,*r.round(5))
     rows.append(r)
  a=np.array(rows)
  print('summary',len(a),'passes raw fixed oracle',(a[:,[1,5,10]]<1).sum(0),'joint',a[:,-2].max(),a[:,-1].min())

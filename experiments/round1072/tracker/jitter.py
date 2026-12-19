import sys
sys.path.insert(0,'../../round1070/path')
from full import *
def get(n,q,e=.008,w=45):
 t,y,h,x,b,use,ramp=signals(n,q,e,1)
 folder={945:'impulse',947:'reunion',970:'coast',1062:'bound',1066:'sharp'}[n]
 f=f'../../round{n}/{folder}/{"high" if e==.008 else "low"}_{q}200_.04_{len(t)-1}_2'
 rawx=np.loadtxt(f+'.txt').reshape(-1,2,3,10)[:,0,1,3]/c
 v=savgol_filter(x,w,4,deriv=1)
 A=integ((1+b)*np.sqrt(1-v*v)-1,initial=0)
 return t,y,h,x,v,A,rawx,use,ramp,f
def trial(n,q,e):
 t,y,h,x,v,A,rawx,use,ramp,f=get(n,q,e)
 z=(y+.046*h-A)[use]
 p=(-v*(rawx-x))[use]
 rms=lambda a:100*np.mean(a*a)**.5/abs(A[use]).max()
 return np.array([rms(z),rms(p),rms(z-p),np.corrcoef(z,p)[0,1],z@p/(p@p),rms((y-A)[use]-p)])
if __name__=='__main__':
 for n in [945,947,970,1062,1066]:
  for e in ([.008,.004] if n in [945,947] else [.008]):
   for q in 'lmp':
    try:print(n,e,q,trial(n,q,e).round(4))
    except FileNotFoundError:pass

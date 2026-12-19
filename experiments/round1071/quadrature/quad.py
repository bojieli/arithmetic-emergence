import sys
sys.path.insert(0,'../../round1070/path')
from full import *
from run import mode,phase,emit,ref
def delta(a,z):
 u=mode(a,2)[0]
 def mag(x):
  v=mode(x,2);b=1+x.mean(1)
  l=abs(v@u.conj())
  return np.c_[l,l/b,np.linalg.norm(v,axis=1)/b]
 p=phase(z)
 from scipy.interpolate import CubicSpline
 r=mag(z)/CubicSpline(phase(a),mag(a))(p)-1
 omega=np.interp(p,phase(a),np.gradient(phase(a)))
 def lag(d):return np.column_stack([np.interp(p-d,p,v) for v in r.T])
 return (lag(np.pi/4)-lag(3*np.pi/4))/(2*omega[:,None])
def trial(n,q,e):
 t,y,h,x,b,use,ramp=signals(n,q,e,1)
 folder={945:'impulse',947:'reunion',970:'coast',1062:'bound',1066:'sharp'}[n]
 a=np.load(f'../../round{"863/third" if q=="p" else "860/memory"}/isolated_{q}200_.04_1080_2.npy')[:,1]
 z=np.load(f'../../round{n}/{folder}/{"high" if e==.008 else "low"}_{q}200_.04_{len(t)-1}_2.npy')[:,1]
 r=delta(a,z)
 k=len(z)//2
 assert abs(delta(a,z[:k])-r[:k]).max()<1e-11
 assert np.all(np.diff((t+y+.046*h)[:,None]+r,axis=0)>0)
 A=integ((1+b)*np.sqrt(1-savgol_filter(x,45,4,deriv=1)**2)-1,initial=0)
 E=(y+.046*h-A)[use]
 Z=np.c_[E,E[:,None]+r[use]]*100/abs(A[use]).max()
 return np.r_[np.mean(Z**2,0)**.5,abs(Z).max(0)]
if __name__=='__main__':
 rows=[]
 for n in [945,947,970,1062,1066]:
  for e in ([.008,.004] if n in [945,947] else [.008]):
   for q in 'lmp':
    try:v=trial(n,q,e)
    except FileNotFoundError:continue
    print(n,e,q,v.round(4));rows.append(v)
 print('passes',(np.array(rows)<1).sum(0))

from bands import *
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
def simulate(args):
 name,l,N,j,amp,dt=args
 f=np.array(list(map(int,name)));p=2*np.pi*j/N
 x,y,z=np.indices((N,5,5)).reshape(3,-1)
 def I(a,b,c):return ((a%N)*5+b%5)*5+c%5
 nbr=[I(x+h,y,z) for h in [1,-1,3,-3]]+[I(x,y+h,z+h*f[x%5]) for h in [1,-1]]
 def M(q):return (4*q-.5*sum(q[j] for j in nbr[:4])-sum(q[j] for j in nbr[4:]))/8
 def T(q):return 2*q-np.roll(q,125)-np.roll(q,-125)
 def mode(px,k,r,b):
  w,v,e=band(f,px,k,r)
  phi=v[x%5,b]*np.exp(1j*(px*x+2*np.pi*(k*y+r*z)/5))
  assert np.max(abs(M(phi)-e[b]*phi))<2.e-12
  return w[b],phi
 a,u=mode(p,0,1,0);b,v=mode(-p,l,1,0);d,w=mode(0,l,2,4)
 v*=np.exp(.37j);norm=np.vdot(w,w).real
 freq=lambda x:2*np.arcsin(.5*dt*x)/dt
 q=2*amp*(u+v).real
 vel=2*amp*(u*np.sin(dt*freq(a))+v*np.sin(dt*freq(b))).imag/dt
 det,g=calc(f,p,-p,0,l,4)
 C=2*d*g*np.exp(.37j)
 assert abs(C-np.vdot(w,u*M(v)+v*M(u)+M(u*v))/norm)<1e-12
 z0=z1=0j;data=[]
 for i in range(round(160/dt)+1):
  t=i*dt
  if i%round(1/dt)==0:
   exact=-C*(np.exp(-1j*(a+b)*t)-np.cos(d*t)+1j*(a+b)*np.sin(d*t)/d)/(d*d-(a+b)**2)
   data.append([t,np.vdot(w,q)/norm/amp**2,z1,exact])
  F=q+.5*q*q;h=T(q)
  force=-(1+q)*M(F)-h/25-T(h)/300
  vel+=dt*(.5 if i==0 else 1)*force;q+=dt*vel
  drive=-C*np.exp(-1j*(freq(a)+freq(b))*t)
  z0,z1=z1,(2-dt*dt*d*d)*z1-z0+dt*dt*drive*(.5 if i==0 else 1)
 a1,a2,a3=np.array(data)[80:,1:].T
 rms=lambda x:np.sqrt(np.mean(abs(x)**2))/160
 prefix='_'.join(map(str,args))
 np.save(prefix,np.array(data))
 return (*args,det,abs(g),rms(a1),rms(a2),rms(a1-a2),rms(a2-a3),abs(a1[-1])/160)
if __name__=='__main__':
 cases=[(name,l,165,4,A,dt) for name,l in [(n,l) for n in ['01234','01324','01243'] for l in [1,2]]+[('03124',3)] for A in [.001,.0005] for dt in [.1,.05]]
 cases +=[(name,1,N,j,.0005,.05) for name in ['01234','01324'] for N,j in [(330,8),(165,6)]]
 with ProcessPoolExecutor(12) as pool:
  for r in pool.map(simulate,cases):print(*r,flush=True)

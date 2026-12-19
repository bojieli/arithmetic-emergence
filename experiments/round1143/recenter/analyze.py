import numpy as np,sys,csv
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates
sys.path.insert(0,'../../round1138/spatial')
from driver import phase,scan,symmetry
t=np.arange(8001);s=np.sqrt(.75);v=.5
m=np.sqrt((2-2*np.cos(4*np.pi/5))/8)
ids=np.array([2393,3548]);i,j=ids
def score(a,b,path='nominal',Z=None,aligned=False):
 if Z is None:
  n=7987 if path=='causal' else 8001
  def get(d):
   x=d[path][:n];q=d[path+'q'][:n]
   w=np.diff(x)
   speed=max(abs(w));amp=min(abs(q[2000:]))/abs(q[0])
   return phase(q),np.r_[0,np.sqrt(np.maximum(0,1-w*w)).cumsum()],speed,amp,np.std(w[2000:])
  p,S,rs,ra,rst=get(a);q,T,bs,ba,bst=get(b)
 else:
  p,q=[phase(d['fixed'][Z+8]) for d in [a,b]]
  S=t;T=t*s;rs=0.;bs=.5;bst=0.;rst=0.
  ra,ba=[min(abs(d['fixed'][Z+8,2000:]))/abs(d['fixed'][Z+8,0]) for d in [a,b]]
  if aligned:q-=m*v*Z
 mininc=min(min(np.diff(p)),min(np.diff(q)))
 maxinc=max(max(np.diff(p)),max(np.diff(q)))
 usable=int(max(rs,bs)<1 and min(ra,ba)>=.05 and mininc>0 and maxinc<np.pi)
 rec=dict(name=path,Z=Z,usable=usable,amax=max(rs,bs),amp=min(ra,ba),mininc=mininc,maxinc=maxinc,reststd=rst,movestd=bst)
 if max(rs,bs)>=1 or min(np.diff(p))<=0:return rec
 y=PchipInterpolator(p,S,extrapolate=False)(q)
 assert np.isfinite(y[2000:]).all()
 pp=lambda i,j:1e6*((y[j]-y[i])/(T[j]-T[i])-1)
 rec.update(winner=pp(i,j),duration=T[j]-T[i],whole=pp(2000,-1),**scan(y,T,1000))
 if Z is None:rec.update(worst3=scan(y,T,3000)['worst'])
 return rec
def driver(R,B):
 p,q=[phase(a['nominalq']) for a in (R,B)]
 inv=PchipInterpolator(p,t);tau=ids*s;xp=q[ids];A=inv(xp)
 print('ages',tau,'error',A-tau,'contributions ppm',(A-tau)*np.array([-1,1])*1e6/np.diff(tau)[0])
 base=PchipInterpolator(t,p)(tau)
 print('phase',xp-base,'rest rate',np.gradient(p)[np.rint(tau).astype(int)])
 r,b=R['endpoint4'],B['endpoint4']
 print('max interpolation difference',*[max(abs((a['endpoint6']-a['endpoint4']).ravel()))/np.max(abs(a['endpoint6'])) for a in [R,B]])
 Z=np.arange(-64,65);h=abs(b)**2
 for aperture in [20,40,64,'sym']:
  if aperture=='sym':D=np.array([symmetry(f) for f in h])
  else:
   use=abs(Z)<=aperture
   D=(h[:,use]@Z[use])/h[:,use].sum(axis=1)
  at=lambda f,x:map_coordinates(f,np.array([np.arange(2),64+x]),order=3)
  d=-np.angle(at(r,-D)*r[:,64].conj())
  c=-np.angle(at(b,D)*b[:,64].conj())
  ppm=lambda u:(np.diff(inv(u))/np.diff(tau)-1)[0]*1e6
  print('shift',aperture,'D',D,'phase from displacement',d,'phase recentered',xp+c-base,'shift ppm',ppm(base+d),'residual ppm',ppm(xp+c))
 print('rest curvature',-np.angle(r[:,65]*r[:,63]/r[:,64]**2))
 print('slack, steering, width',*[min(float(y[k]) for y in [R,B]) for k in ['slack','budget','width']])
def save(f,x):
 with open(f+'.csv','w') as g:
  w=csv.DictWriter(g,fieldnames=x[0]);w.writeheader();w.writerows(x)
def run(grid):
 a,b=[np.load('readings/'+grid+tag+'.npz') for tag in ('rest','wide')]
 rec=[];fixed=[]
 print(grid)
 for name in ['nominal','direct','taper','hann20','hann40','hann64','trailing21','trailing101','causal']:
  r=score(a,b,name);rec.append(r);print(name,*[k+'='+str(round(float(r.get(k,np.nan)),4)) for k in ['usable','amax','amp','winner','duration','whole','worst','i','j','bad','worst3']])
 for path in ['aligned','zeroed']:
  for z in range(-8,9):
   r=score(a,b,path,z,path=='aligned');fixed.append(r)
   print(path,z,*[round(float(r.get(k,np.nan)),3) for k in ['usable','amp','whole','winner','worst','bad']])
 driver(a,b)
 save(grid,rec);save(grid+'-offset',fixed)
if __name__=='__main__':
 for grid in sys.argv[1:]:run(grid)

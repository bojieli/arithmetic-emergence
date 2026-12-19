import numpy as np,subprocess,io,csv
from pathlib import Path
from scipy.special import erf
from concurrent.futures import ThreadPoolExecutor
from scipy.interpolate import PchipInterpolator
root=Path('../../round1240/ground')
r,U,F,G=np.loadtxt(root/'profile.txt').T
w,v,C,*_=np.loadtxt(root/'params.txt')
c=np.sqrt(.95)
m0=.4156269377774534;m1=.3594356706798569
def S(z):
 z=np.clip(z,0,1)
 return z**3*(10-15*z+6*z*z)
def I(t,d):
 z=np.clip((t-112)/d,0,1)
 return d*z**4*(2.5-3*z+z*z)+np.maximum(0,t-112-d)
def profile(h,T,margin,k,d=0,b=0):
 x=np.arange(1,int(np.ceil((c*T+margin)/h))+1)*h
 f,g,m=[np.interp(x,r,z,right=0) for z in (F,G,U)]
 m[x>1024]=C/x[x>1024]
 z1,z2=w,v
 if 'gauss' in k:
  W=16;A=.08
  z1,z2=m0,m1
  f=g=A*np.exp(-.5*(x/W)**2)
  m=(m0**2+m1**2)*A*A*np.sqrt(np.pi)*W**3*erf(x/W)/(8*c**2*x)
 shift=-m;rate=0*x
 if d:
  bump=np.ones_like(x)
  if k=='taper':bump=1-S((x-c*T-64)/80)
  prim=c*b/2*I(x/c,d)
  shift=shift+prim*bump/x
  rate=b*c/2*S((x/c-112)/d)*bump/x
  if k=='taper':
   y=np.clip((x-c*T-64)/80,0,1)
   rate-=c*prim*30*y*y*(1-y)**2/(80*x)
 return np.c_[f,g,shift,rate,x*0+z1,x*0+z2]
def tasks():
 for h in (.5,1):
  for k in ('ground','gauss','linear','freegauss'):yield (h,768,86,k,0,0)
  yield h,640,86,'ground',0,0
  for d in (24,96):
   for b in (.02,-.02):
    yield h,520,86,'ground',d,b
    if h==.5:yield h,520,640,'taper',d,b
def execute(key):
 h,T,margin,k,d,b=key
 buf=io.BytesIO();np.savetxt(buf,profile(*key))
 data=np.loadtxt(subprocess.check_output(['./audit',*map(str,[h,T,margin,int(k in ('linear','freegauss'))])],input=buf.getvalue()).splitlines())
 print(key,flush=True)
 return key,data
def old(key):
 h,T,margin,k,d,b=key
 if T==768:return np.loadtxt(f'../../round1242/binding/{k}_{h}_4_768.csv',delimiter=',',skiprows=1)
 return np.load(f'../../round1241/scalar/data/{h}_{d}_{b}.npz')['q']
def save(name,rows):
 with open(name+'.csv','w') as f:
  wr=csv.DictWriter(f,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)
def intervals(q,rest,d,b,center=False):
 t=q[:,0]; pred=t+b*I(t,d)
 def phi(z):
  a=z[:,5:9]
  if center:a=(4*a-z[:,10:14])/3
  return np.unwrap(np.angle(a[:,::2]+1j*a[:,1::2]),axis=0)
 p=phi(q)
 ages=np.column_stack([PchipInterpolator(h,rest[:,0])(v) for h,v in zip(phi(rest).T,p.T)])
 i=np.flatnonzero((t>=280)&(t<=460))
 a,j=np.where((pred[i,None]-pred[None,i])>=32-1e-10)
 a,j=i[a],i[j]
 rates=1e6*((ages[a]-ages[j])/(pred[a]-pred[j])[:,None]-1)
 return np.max(np.abs(np.c_[rates,rates[:,1]-rates[:,0]]),axis=0)
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool: data=dict(pool.map(execute,tasks()))
 comp=[];bounds=[];shell=[]
 for key,q in data.items():
  h,T,margin,k,d,b=key
  base=old(key)
  if margin==86:
   diff=np.max(abs(q[::2,:10]-base),axis=0)
   comp.append(dict(h=h,T=T,k=k,d=d,b=b,dQ=diff[2],dL=diff[3],dE=diff[1],dC=diff[4],dprobe=max(diff[5:]),minlaunch=min(q[:,3]/q[0,2]),mintotal=min(q[:,4]/q[0,1]),drift=max(abs(q[:,1]/q[0,1]-1))))
  if T==768:
   for i in (15,17):
    x=q[:,i+1]/q[0,i]
    bounds.append(dict(h=h,k=k,i=i,initial=x[0],at256=x[1024],at512=x[2048],at768=x[3072],min=min(x),mint=q[np.argmin(x),0],mininstant=min(q[:,i+1]/q[:,i]),avg=np.mean(x[[0,1024,2048]]),minnorm=min(q[:,i]/q[0,i]),maxnorm=max(q[:,i]/q[0,i])))
  if d:
   z=data[h,T,86,'ground',d,b]
   rest=data[h,640,86,'ground',0,0]
   y=intervals(q,rest,d,b)
   x=intervals(q,rest,d,b,True)
   shell.append(dict(h=h,k=k,d=d,b=b,dprobe=np.max(abs(q[:,5:15]-z[:,5:15])),nonmode=np.max(abs(q[:,15:]-z[:,15:])),total=q[0,1],minall=min(q[:,4]/q[0,1]),dinner=np.max(abs(q[:,3:5]-z[:,3:5])),peak1=y[0],peak2=y[1],pair=y[2],center1=x[0],center2=x[1],centerpair=x[2],drift=max(abs(q[:,1]/q[0,1]-1))))
 save('compare',comp);save('bounds',bounds);save('shell',shell)

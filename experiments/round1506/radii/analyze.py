from pathlib import Path
import json,hashlib,sys,math
import numpy as np
def peak(x):return float(np.max(abs(x)))
def rms(x):return np.sqrt(np.mean(x*x))
def derivative(x):
 return sum(2*(-1)**(k+1)*math.comb(16,8+k)/(k*math.comb(16,8))*(x[8+k:len(x)-8+k]-x[8-k:len(x)-8-k]) for k in range(1,9))
def integrate(y,w):
 return np.cumsum(sum(v*y[i:i+60000:8] for i,v in enumerate(w)),axis=0)
def analyze(a,base):
 nc=np.array([989,5888,-928,10496,-4540,10496,-928,5888,989])*4/28350
 sim=np.array([1,4,2,4,2,4,2,4,1])/6
 for k in range(10):
  assert abs(nc@(np.arange(9)/8)**k-4/(k+1))<1e-12
 q=a[:,:2];start=q[0,0]
 err=peak(q[:,0]-base)/abs(start)
 assert err<1e-8
 y=a[:,2:]/start
 change=(q[8::8]-q[0])/start
 integ=integrate(y,nc)
 alt=integrate(y,sim)
 mix=np.array([[1,1],[1,1],[1,0],[1,0],[0,1]])
 rates=y@mix
 result=dict(overlap=err)
 fail=False
 for j,title in enumerate(('global','core')):
  den=peak(change[:,j])
  deriv=derivative(q[:,j]/start)
  closure=peak((integ@mix)[:,j]-change[:,j])/den
  quad=peak(((integ-alt)@mix)[:,j])/den
  diff=float(rms(deriv-rates[8:-8,j])/rms(deriv))
  result.update({title+'Peak':den,title+'Closure':closure,title+'Quad':quad,title+'Derivative':diff})
  fail|=max(closure,quad)>.01 or diff>.001
 ix=np.flatnonzero(abs(change[:,0])>=.001)
 k=int(ix[0] if len(ix) else np.argmax(abs(change[:,0])))
 c,d,e,f,g=map(float,integ[k])
 result.update(flag=bool(fail),crossed=bool(len(ix)),time=4*(k+1),net=float(change[k,0]),core=float(change[k,1]),inside=c+d,outside=e+f,cubic=c+e,quartic=d+f,flux=g,cubicInside=c,quarticInside=d,cubicOutside=e,quarticOutside=f)
 return result
def panels(y,c,s):
 return sum(v*y[i:i+60000:8] for i,v in enumerate(c))*s
def terms(z):
 return np.column_stack([z[:,0]+z[:,1],z[:,2]+z[:,3],z[:,4]])
def measure(a):
 q=a[:,:,2:]/a[:1,:,0,None]
 y=(q[:,1]-q[:,0])*np.minimum(1,(30000-.5*np.arange(len(a)))/1200)[:,None]
 u=terms(panels(y,[989,5888,-928,10496,-4540,10496,-928,5888,989],4/28350))
 v=terms(panels(y,[7,32,12,32,14,32,12,32,7],1/45))
 assert u.shape==v.shape==(7500,3)
 dq=(a[:,:,:2]-a[:1,:,:2])/a[:1,:,0,None]
 q=dq[:,1]-dq[:,0]
 weight=np.minimum(1,(30000-.5*np.arange(len(a)))/1200)
 base=np.diff((q*weight[:,None])[::8],axis=0)
 def direct(c,s):
  x=base.copy()
  x[-300:]+=panels(q,c,s)[-300:]/1200
  return np.column_stack([x[:,1],x[:,0]-x[:,1]])
 def flux(z):return np.column_stack([z[:,0]+z[:,2],z[:,1]-z[:,2]])
 d=direct([989,5888,-928,10496,-4540,10496,-928,5888,989],4/28350)
 e=direct([7,32,12,32,14,32,12,32,7],1/45)
 allseries=np.stack([u[:,:2],d,flux(u),e,flux(v),v[:,:2]],axis=1)
 c=np.zeros((7501,6,2))
 c[1:]=allseries.cumsum(0)
 widths=set(range(100,1201,20))|set(range(240,361,4))
 vals={}
 for w in sorted(widths|{2*i for i in widths}):
  m=w//4
  x=np.concatenate([c[1:m],c[m:]-c[:-m],c[-1]-c[-m:-1]])
  assert len(x)==7500+m-1
  vals[w]=(np.sum(abs(x[:,:,0])+abs(x[:,:,1])-abs(x.sum(2)),axis=0)/m).tolist()
 return [[w,vals[w],vals[2*w]] for w in sorted(widths)]
def run(name):
 path=Path(name)
 assert path.stat().st_size==60001*4*2*7*8
 a=np.memmap(path,mode='r',dtype='<f8',shape=(60001,4,2,7))
 assert np.isfinite(a).all()
 ref=Path('/dev/shm/ae1403')/path.name
 old=np.memmap(ref,mode='r',dtype='<f8',shape=(60001,2,7))
 sha=hashlib.sha256(old).hexdigest()
 assert sha==json.loads(ref.with_suffix('.out').read_text())['sha256']
 overlap=peak((a[:,1]-old)/old[:1,:,0,None])
 assert overlap<1e-8
 rows=[]
 for j,r in enumerate([12,24,48,96]):
  z=a[:,j]
  rows.append(dict(radius=r,checks=[analyze(z[:,i],old[:,i,0]) for i in range(2)],pairs=measure(z)))
 return dict(sha256=hashlib.sha256(a).hexdigest(),reference=sha,overlap=overlap,rows=rows)
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),allow_nan=False))

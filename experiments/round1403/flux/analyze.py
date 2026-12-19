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
def run(name):
 path=Path(name)
 a=np.memmap(path,mode='r',dtype='<f8',shape=(60001,2,7))
 assert np.isfinite(a).all()
 ref=Path('/dev/shm/ae1370')/path.name
 old=np.memmap(ref,mode='r',dtype='<f8',shape=(60001,5,389))
 sha=hashlib.sha256(old).hexdigest()
 assert sha==json.loads(ref.with_suffix('.out').read_text())['sha256']
 rows=[analyze(a[:,i],old[:,j,4]) for i,j in enumerate((0,3))]
 return dict(sha256=hashlib.sha256(a).hexdigest(),reference=sha,rows=rows)
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),allow_nan=False))

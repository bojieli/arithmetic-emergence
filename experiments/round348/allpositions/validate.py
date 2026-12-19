from bump import *
from scipy.integrate import quad
def direct(tag,w,t,x,j):
 if t==0:return 0.
 u,p=spec('01234',j);v,q=spec(tag,j)
 lam=np.r_[u,v];r=np.r_[p,-q]*lam
 a=max(-20.,x-c*t);b=min(20.,x+c*t)
 if b<=a:return 0.
 def fn(s):
  arg=np.sqrt(lam*max(0.,t*t-((x-s)/c)**2))
  f=math.exp(1.-1./(1.-(s/20.)**2))*math.cos(w*s)
  return -.5*t/c*f*np.dot(r,np.divide(j1(arg),arg,out=np.full_like(arg,.5),where=arg!=0))
 return quad(fn,a,b,epsabs=1.e-13,epsrel=1.e-10,limit=300)[0]
D=json.loads(Path('scan.json').read_text());O={}
for k,v in D.items():
 tag,w=k.split('/')
 observed=max(abs(direct(tag,float(w),v['time'],v['location'],j)) for j in (1,2))
 print(k,observed,v['peak'],abs(observed-v['peak']),flush=True)
 assert abs(observed-v['peak'])<=v['spatial']+1.e-11
 O[k]=float(observed)
Path('validate.json').write_text(json.dumps(O))

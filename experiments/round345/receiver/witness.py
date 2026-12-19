from signed import *
from verify import direct
from scipy.optimize import minimize_scalar
def bounded(A,V):
 ids=np.arange(len(A))%4==3
 best=math.inf
 for j in range(10):
  try:p,w=solve(A[ids],V)
  except ValueError:
   if j:break
   raise
  z=abs(A@p)
  if z.max()<best:best=z.max();out=p
  if z.max()-z[ids].max()<max(1.e-11,z.max()*1.e-4):break
  ids[np.argsort(-z)[0:48]]=True
 return out
def amplitude(p,k):
 # finite support at integer multiples of 1/40. Even and 80π periodic.
 L=40*math.pi
 x=np.linspace(0,L,1601)
 y=np.abs(np.cos(np.outer(x,k))@p)
 ids=1+np.where((y[1:-1]>y[2:])&(y[1:-1]>=y[:-2]))[0]
 vals=[float(y.max())]
 for i in ids:
  g=minimize_scalar(lambda w:-abs(np.cos(w*k)@p),bounds=(x[i-1],x[i+1]),method='bounded')
  vals.append(float(-g.fun))
 # Continuous bound by piecewise interpolation in W.
 f=coef(np.cos(np.outer(nodes(126,.25),k))@p)
 return max(vals),float(np.max(abs(f)))+rem(.25,2,np.sum(abs(p)))
def trial(pair,det,V):
 k=np.arange(81)/40
 tag,swap=pair.split('/')
 t=np.arange(1,257)/8
 A=both(mat(pair,k,t),k,det)
 p=bounded(A,V)
 q=p*p;q[0]*=2
 tt=nodes(32,.125);ix=p!=0
 sample=both(mat(pair,k[ix],tt),k[ix],det)@p[ix]
 v=coef(sample)
 peak,cap=amplitude(p,k)
 directA=np.stack([direct('01234',j,k)-direct(tag,3-j if swap=='1' else j,k) for j in (1,2)]).reshape(-1,len(k))
 directA=both(directA,k,det)
 assert abs(sum(p)-1)<1.e-10 and sum(abs(p))<=V+1.e-10
 assert np.max(abs(directA-A))<5e-11
 return dict(pair=pair,upper=float(np.max(abs(v)))+rem(.125,math.sqrt((c*2)**2+8*mu),2*V),sample=float(np.max(abs(A@p))),p=sparse(p),amplitude=peak,peak_bound=cap,variation=float(np.sum(abs(p))),curvature=float(p@k**2),gradient=float((q@k**2)/q.sum()),directerr=float(np.max(abs(directA-A))),directpeak=float(np.max(abs(directA@p))))
if __name__=='__main__':
 G=json.loads(Path('signed.json').read_text());D={}
 for key,g in G.items():
  det,V=key.split('/');det=int(det);V=float(V)
  cases=sorted(g,key=lambda z:g[z]['lower'])[:2]
  if '01214/0' not in cases:cases.append('01214/0')
  D[key]={}
  for pair in cases:
   z=trial(pair,det,V)
   D[key][pair]=z
   print(key,pair,g[pair]['lower'],z['upper'],z['gradient'],z['amplitude'],z['peak_bound'],flush=True)
 Path('witness.json').write_text(json.dumps(D))

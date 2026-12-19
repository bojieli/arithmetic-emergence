from dual import *
from witness import amplitude,direct
def bounded2(A,B,V):
 ids=np.arange(len(A))%257%4==0
 best=math.inf
 for j in range(16):
  try:(p,q),w=pairlp(A[ids],B[ids],V)
  except ValueError:
   if j:break
   raise
  z=abs(A@p-B@q)
  if z.max()<best:best=z.max();out=p,q
  if z.max()-z[ids].max()<max(1.e-10,z.max()*1.e-4):break
  sel=np.nonzero(~ids)[0]
  ids[sel[np.argsort(-z[sel])[:48]]]=True
 return out
def stats(k,p):
 q=p*p;q[0]*=2
 est,cap=amplitude(p,k)
 return dict(p=sparse(p),amplitude=est,peak_bound=cap,variation=float(np.sum(abs(p))),curvature=float(p@k**2),gradient=float((q@k**2)/q.sum()))
def trial(pair,neutral,V):
 k=np.arange(81)/40
 tag,swap=pair.split('/')
 t=np.arange(257)/8
 def get(tag,sw,k,t):return sysmat(responses(tag,k,t,neutral),k,sw,neutral)
 A=get('01234',False,k,t);B=get(tag,int(swap),k,t)
 p,q=bounded2(A,B,V)
 tt=nodes(32,.125)
 def evaluate(tag,sw,p):
  ix=p!=0
  return get(tag,sw,k[ix],tt)@p[ix]
 f=evaluate('01234',False,p)-evaluate(tag,int(swap),q)
 v=coef(f)
 def directmat(tag,sw):
  R=np.stack([np.r_[np.ones((1,len(k))),direct(tag,j,k)] for j in ((1,2,0) if neutral else (1,2))])
  return sysmat(R,k,sw,neutral)
 C=directmat('01234',False);D=directmat(tag,int(swap))
 assert all(abs(sum(x)-1)<1.e-10 and sum(abs(x))<=V+1.e-10 for x in [p,q])
 err=max(np.max(abs(C-A)),np.max(abs(D-B)))
 assert err<5e-11
 return dict(pair=pair,upper=float(np.max(abs(v)))+rem(.125,math.sqrt((c*2)**2+8*mu),2*V),sample=float(np.max(abs(A@p-B@q))),target=stats(k,p),alternate=stats(k,q),directerr=float(err),directpeak=float(np.max(abs(C@p-D@q))))
if __name__=='__main__':
 G=json.loads(Path('dual.json').read_text());D={}
 for key,g in G.items():
  neutral,V=map(int,key.split('/'))
  cases=sorted(g,key=lambda z:g[z]['lower'])[:2]
  if '01214/0' not in cases:cases.append('01214/0')
  D[key]={}
  for pair in cases:
   z=trial(pair,neutral,V);D[key][pair]=z
   print(key,pair,g[pair]['lower'],z['upper'],z['target']['gradient'],z['alternate']['gradient'],flush=True)
 Path('candidates.json').write_text(json.dumps(D))

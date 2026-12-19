from robust import *
from verify import direct
def array(v):
 w=np.zeros(260)
 for i,x in v['w'].items():w[int(i)]=x
 return w
def sensitivity(X,w):
 # X already includes half-scale. Bound absolute response sums on the entire interval in k.
 m=len(w)//2
 return 2*float(np.max(abs(w[m:])@abs(X[m:]))+np.sum(abs(w[m:]))*rem(.04,c*32+8,1+4*mu*32**2))
def verify(A,B,v):
 w=array(v);m=len(w)//2
 assert sum(abs(w))<1+1.e-12
 x=w[:m]@A[:m];y=w[m:]@A[m:]
 u=-w@B
 def score(g):return val(x+g*y)+val(u)-offset(g)
 lo,hi=v['lo'],v['hi']
 lower=min(score(.25),score(4))
 assert abs(lower-v['lower'])<1e-11
 assert min(score(lo),score(hi))>2.e-6-1.e-10
 a=sensitivity(A,w);b=sensitivity(B,w)
 return dict(weight=float(sum(abs(w[m:]))),absolute=2*(a+b),relative=2*(2*a+.5*b),equal_relative=2*(.5*a+.5*b),new_min=float(min(score(lo),score(hi))))
def check(pair,v):
 tag,sw=pair.split('/')
 k=np.r_[np.arange(81)/40,np.random.default_rng(343).uniform(0,2,60)]
 def G(tag,sw):
  R=np.stack([np.r_[np.ones((1,len(k))),direct(tag,j,k)][::4] for j in (1,2)])
  return scaled(sysmat(R,k,sw,False),.5)
 A=G('01234',0);B=G(tag,int(sw))
 w=array(v)
 lo=min(val(w@scaled(A,g))+val(-w@B) for g in (.25,4))
 print(pair,lo,v['lower'],flush=True)
 assert lo>=v['lower']-1.e-10
 return lo
if __name__=='__main__':
 D=json.loads(Path('robust.json').read_text())
 k=nodes(2,.04);t=np.arange(65)/2
 A=pre(scaled(sysmat(responses('01234',k,t,False),k,False,False),.5))
 O={}
 for pair,v in D.items():
  tag,sw=pair.split('/')
  M=responses(tag,k,t,False)
  B=pre(scaled(sysmat(M,k,int(sw),False),.5))
  O[pair]=verify(A,B,v)
 for pair in sorted(D,key=lambda s:D[s]['lower'])[:4]:
  O[pair]['direct']=check(pair,D[pair])
 Path('drift.json').write_text(json.dumps(O))

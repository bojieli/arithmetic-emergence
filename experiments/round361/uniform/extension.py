import numpy as np,itertools
from scipy.sparse import csr_matrix
def test(tw):
 n=625
 ix=lambda x,y,w,z:((x%5*5+y%5)*5+w%5)*5+z%5
 edges=np.array([(ix(x,y,w,z),j)for x,y,w,z in itertools.product(range(5),repeat=4)for j in [ix(x+1,y,w,z),ix(x,y+1,w,z+tw*x),ix(x,y,w+1,z)]])
 i,j=edges.T
 G=csr_matrix((np.tile([1.,-1.],3*n),(np.repeat(np.arange(3*n),2),edges.ravel())),shape=(3*n,n))
 L=G.T@G
 val,V=np.linalg.eigh(L.toarray())
 pos=np.where(val>1e-8)[0]
 idx=pos[np.unique(np.clip(np.arange(0,len(pos)+1,len(pos)//10)[:,None]+np.array([-1,0,1]),0,len(pos)-1))]
 lam=val[idx];v=V[:,idx]
 ph=np.arange(8)*np.pi/4
 q0=(v[:,:,None]*np.cos(ph)).reshape(n,-1)
 p0=(v[:,:,None]*np.sqrt(lam)[None,:,None]*np.sin(ph)).reshape(n,-1)
 print('twist rank min max',tw,len(pos),lam.min(),lam.max())
 for a,b,c in itertools.product([-.25,0,.25],[-.25,0,.25],[-.0625,0,.0625]):
  pred=a+b+c*lam
  def H(q,p):
   t=np.tanh(q)
   z=q+c*t*(L@q)
   return .5*((np.exp(2*a*t)*p**2).sum(0)+(np.exp(b*(t[i]+t[j]))*(G@z)**2).sum(0))
  def test_s(s):
   h=1e-5
   def y(e):
    q=s+e*v
    z=q+c*np.tanh(q)*(L@q)
    return np.exp(.5*b*(np.tanh(q[i])+np.tanh(q[j])))*(G@z)
   return np.exp(a*np.tanh(s))*np.linalg.norm((y(h)-y(-h))/(2*h),axis=0)
  h=1.e-4
  der=(np.log(test_s(h))-np.log(test_s(-h)))/(2*h)
  errors=[]
  for amp in [.08,.04,.02,.01]:
   h=1e-5
   response=(H(q0*amp+h,p0*amp)-H(q0*amp-h,p0*amp))/(2*h)
   measure=response.reshape(-1,8).mean(1)/(.5*amp**2*lam)
   errors.append(max(abs(measure-pred)))
  print('rule',tw,a,b,c,pred.min(),pred.max(),max(abs(der-pred)),*errors)
  assert max(abs(der-pred))<2e-6 and errors[-1]<.0001
for tw in [1,0]:test(tw)

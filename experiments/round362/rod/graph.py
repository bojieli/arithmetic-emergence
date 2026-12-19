from fractions import Fraction as Q
from math import comb,prod,exp,tanh,pi,sin,cos,sqrt
import numpy as np,json
nodes=range(-3,4)
w={i:prod((Q(1,5)-j)/(i-j)for j in nodes if i!=j)for i in nodes}
for j in range(7):assert sum(w[i]*i**j for i in nodes)==Q(1,5)**j
A={j:int(j==0)-sum(w[i]*w.get(i-j,0)for i in nodes)for j in range(7)}
C={}
for j in range(6,-1,-1):
 C[j]=A[j]*(-1)**j
 for i in range(j+1):A[i]-=C[j]*comb(2*j,i+j)*(-1)**i
assert not any(A.values()) and all(C[j]>0 if j>=4 else C[j]==0 for j in range(7))
print('deficit',C)
def graph(twist):
 dim=(10,3,3,5)
 idx=np.arange(prod(dim)).reshape(dim)
 x,y,r,z=np.indices(dim)
 I=np.eye(idx.size);M=I*0;G=I*0;err=0.;floors=[]
 blocks=[]
 for u in [idx[(x+1)%10,y,r,z],idx[x,(y+1)%3,r,(z+twist*x)%5],idx[x,y,(r+1)%3,z]]:
  U=I[u.ravel()]
  V=np.linalg.matrix_power(U,5)
  f=sum(float(w[j])*np.linalg.matrix_power(V if j>=0 else V.T,abs(j))for j in nodes)
  R=U-f
  H=R.T@R;dm=[R]
  for l in (4,5,6):
   Z=sqrt(C[l])*np.linalg.matrix_power(I-V,l)
   dm.append(Z);H+=Z.T@Z
  err=max(err,abs(H-(2*I-U@f.T-f@U.T)).max())
  dg=(I-V)/5
  G+=dg.T@dg;M+=H;blocks.append((dm,dg))
  assert max(abs(R.sum(axis=1)))<1e-12
 assert err<1e-12 and np.max(abs(G@M-M@G))<1e-12
 for H in (G,M,M+G):floors.append(np.linalg.eigvalsh(H)[0])
 assert min(floors)>-1e-11
 # finite local energy curvature at a uniform site background s
 vals=[];rng=np.random.default_rng(3621)
 for s in [.0,.18,-.25]:
  a,b,c=2.,-1.,0.
  t=tanh(s)
  h=rng.normal(size=len(I));h/=np.linalg.norm(h)
  def pot(q):
   t=np.tanh(q)
   return sum(sum(np.dot(np.exp(2*b*t),(D@q)**2)for D in dm)+np.dot(np.exp(2*c*t),(dg@q)**2)for dm,dg in blocks)/2
  epsilon=.0001;u=np.full_like(h,s)
  curv=(pot(u+epsilon*h)+pot(u-epsilon*h)-2*pot(u))/epsilon**2
  exact=h@(exp(2*b*t)*M+exp(2*c*t)*G)@h
  assert abs(curv-exact)<1e-7
  vals.append(float(abs(curv-exact)))
 print('graph twist identity error, min eigenvalues, max curvature error',twist,err,floors,max(vals))
 return [float(err),[float(v)for v in floors],vals]
def symbol(x):
 D=sum(float(w[j])*np.exp(1j*(1-5*j)*x) for j in nodes)
 dD=sum(float(w[j])*1j*(1-5*j)*np.exp(1j*(1-5*j)*x) for j in nodes)
 z=4*sin(2.5*x)**2;dz=10*sin(5*x)
 H=sum(float(C[j])*z**j for j in (4,5,6))+abs(1-D)**2
 dH=sum(float(C[j])*j*z**(j-1)*dz for j in (4,5,6))-2*((1-D).conjugate()*dD).real
 return D,dD,H,dH,z,dz
def evaluate(r,p,improve):
 faces=[symbol(x)for x in p]
 if r:
  X=np.roll(np.eye(5),-1,axis=0)
  Y=np.diag(np.exp(2j*pi*r*np.arange(5)/5))
  T=4*np.eye(5,dtype=complex);dT=0*T
  for U,k,S in zip([X,Y],p,faces):
   D,dD=S[:2];T-=D*U+(D*U).conj().T
   dT-=k*(dD*U+(dD*U).conj().T)
  vals,V=np.linalg.eigh(T)
  M=vals+faces[2][2]
  DM=(V.conj().T@dT@V).diagonal().real+p[2]*faces[2][3]
 else:
  M=np.array([sum(F[2]for F in faces)])
  DM=np.array([sum(k*F[3]for k,F in zip(p,faces))])
 G=DG=0.
 for k,F in zip(p,faces):
  z,dz=F[-2:]
  G+=(z+improve*(z*z/12+z**3/90))/25
  DG+=k*dz*(1+improve*(z/6+z**2/30))/25
 return M,DM,G,DG
def trials():
 rows=[];maxerr=0.
 for imp in (0,1):
  for direction in [(1,0,0),(1,2,3)]:
   n=np.array(direction)/np.linalg.norm(direction)
   for r in (0,1,2):
    hist=[]
    for radius in [.16,.08,.04,.02,.01]:
     p=n*radius
     M,DM,G,DG=evaluate(r,p,imp)
     R=M+G;V=(DM+DG)/(2*R)
     soft=1+G/R
     defect=soft-1-V
     # Evaluate the small residual without subtracting the leading unit.
     diff=(G-.5*DG-.5*DM)/R
     assert max(abs(diff-defect))<1e-14
     def logE(s,stretch):
      if stretch:
       A,_,B,_=evaluate(r,p*exp(s),imp)
       return s+.5*np.log(A+B)
      return .5*np.log(np.exp(2*s)*M+np.exp(4*s)*G)
     def fd(stretch):
      h=.0004
      return sum(c*logE(h*i,stretch) for i,c in [(-2,1),(-1,-8),(1,8),(2,-1)])/(12*h)
     err=max(max(abs(fd(True)-1-V)),max(abs(fd(False)-soft)))
     maxerr=max(maxerr,err)
     hist.append(float(max(abs(diff))))
     rows.append(dict(imp=imp,axis=direction,r=r,radius=radius,M=M.tolist(),G=G,soft=soft.tolist(),kgrad=V.tolist(),defect=diff.tolist(),error=err))
    print('stencil,axis,r',imp,direction,r,'defects',' '.join('%.7g'%x for x in hist),'order',np.log2(hist[-2]/hist[-1]))
 print('max derivative check',maxerr)
 assert maxerr<1e-8
 return rows
if __name__=="__main__":json.dump(dict(graph=[graph(t)for t in [1,0]],trials=trials()),open('graph.json','w'),indent=1)

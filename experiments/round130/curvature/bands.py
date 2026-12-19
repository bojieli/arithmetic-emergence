"""Independent spectral check on a five-site magnetic cell. Requires NumPy."""
import numpy as np,json
K=.20890894205034952
h=.2;gamma=.001
f=-.8+.2*np.log([84.79318771573914,35.209983648649875,35.209983648649875,84.79318771573914])
e=1+h*h*f[0]
e=np.array([1,e,e,1.]);e/=np.mean(e)
unit=np.eye(5)
def spatial(r,hi,blend,axis,p):
 shift=np.roll(unit,1,axis=1)
 flux=np.diag(np.exp(2j*np.pi*r*np.arange(5)/5))
 moves=[(-1 if hi else 1)*np.exp(1j*h*p*(j==axis))*m for j,m in enumerate((shift,flux,unit))]
 def lap(s):
  z=sum(np.linalg.matrix_power(a,s) for a in moves)
  return 6*unit-z-z.conj().T
 L=K*lap(1)+lap(5)
 D=K*(.8*lap(1)+.2*lap(4)) if blend else L
 return L,D
def transfer(L,D,bias):
 eye=np.eye(len(L))
 U=np.eye(2*len(L))
 for slope,b in zip(f,bias*e):
  s=b/np.sqrt(1+b*b)
  v=(2+h*h*slope)*eye-h*h*(L-2*gamma*s*D)
  U=np.block([[v,-eye],[eye,0.*eye]])@U
 return U
def scalar(l,d,bias):
 A=transfer(np.array([[l]]),np.array([[d]]),bias)
 theta=np.arccos(.5*np.trace(A))
 prev=(np.exp(-1j*theta)-A[0,0])/A[0,1]
 return theta/(4*h),prev,A
def test(r,hi,blend,axis,p,bias):
 L,D=spatial(r,hi,blend,axis,p)
 eig,vec=np.linalg.eigh(L)
 idx=-1 if hi else 0
 chi=vec[:,idx]
 lam=eig[idx]
 mu=np.vdot(chi,D@chi).real
 projection=scalar(lam,mu,bias)[0]
 U=transfer(L,D,bias)
 vals,vecs=np.linalg.eig(U)
 imin=np.argmin(abs(vals-np.exp(-4j*h*projection)))
 v=vecs[:,imin];q=v[:5];u=v[5:]
 omega=-np.angle(vals[imin])/(4*h)
 norm=np.vdot(q,q).real
 err=np.linalg.norm(q-chi*np.vdot(chi,q))**2/norm
 gap=min(abs(z-vals[imin]) for i,z in enumerate(vals) if i!=imin)
 sig=np.array([np.vdot(v[:5],v[5:]).imag for v in vecs.T])
 return dict(omega=omega,projection=projection,outside=err,stability=max(abs(abs(vals)-1)),gap=gap,
  Ksign=np.vdot(q,u).imag/norm,min_signature=min(sig[vals.imag<0]),
  commutator=np.linalg.norm(L@D-D@L),mu=mu,lam=lam)
def invariant(l,d):
 w,p,U=scalar(l,d,0)
 basis=np.array([[1,0],[p.real,p.imag]])
 inv=np.linalg.inv(basis)
 Q=(w*p.imag/(2*h))*(inv.T@inv)
 a=1.+0j;b=p
 vals=[]
 for slope in f:
  vals.append(abs(a)**2)
  a,b=(2+h*h*(slope-l))*a-b,a
 return dict(energy_min=min(np.linalg.eigvalsh(Q)),defect=np.linalg.norm(U.T@Q@U-Q)/np.linalg.norm(Q),
   slope=-gamma*h*d*np.mean(e*vals)/p.imag,derivative=h*np.mean(vals)/(2*p.imag),signature=p.imag)
def rest(r,hi,blend,axis,bias):
 row=test(r,hi,blend,axis,0,bias)
 def w(p,b):return test(r,hi,blend,axis,p,b)['omega']
 for key,s in [('coarse',.002),('fine',.001)]:
  slope=(w(0,bias+s)-w(0,bias-s))/(2*s)
  curv=(w(s,bias)+w(-s,bias)-2*row['omega'])/s**2
  row[key]=dict(slope=slope,curvature=curv,acceleration=-slope*curv)
 if not bias:
  q=invariant(row['lam'],row['mu'])
  q['W_curvature']=q['derivative']*(1-2*hi)*2*h*h*(25+K)
  row['invariant']=q
 return row
rows=[]
for r in (1,2):
 for hi in (0,1):
  for blend in (0,1):
   for axis in range(3):
    for bias in [0.,.03,-.03,.3,-.3,1.,-1.]:
     for p in (0.,.1,.3,.6):
      row=test(r,hi,blend,axis,p,bias) if p else rest(r,hi,blend,axis,bias)
      rows.append(dict(r=r,hi=hi,blend=blend,axis=axis,bias=bias,p=p,**row))
print(json.dumps(dict(numpy=np.__version__,rows=rows),allow_nan=False,indent=1))

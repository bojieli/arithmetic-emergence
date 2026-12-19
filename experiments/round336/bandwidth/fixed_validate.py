from solve import *
def evolve(tag,d,x,j):
 # Direct 5x5 complex cell evolution, no diagonalization.
 L=np.eye(25,dtype=complex)*4
 for i in range(25):
  m,s=divmod(i,5)
  for h in (-1,1):
   L[i,5*((m+h)%5)+s]=-1
   L[i,5*m+((s+h)%5)]=-np.exp(2j*np.pi*j*h*int(tag[m])/5)
 U=np.zeros((len(x),25),complex);U[:,0]=1
 prev=U.copy()
 D=-.04*K0/d**2*L.T
 out=[U[:,0]]
 for gain in temporal(np.arange(160*d)):
  prev,U=U,(gain-x[:,None])*U + U@D - prev
  out.append(U[:,0])
 mat=np.asarray(out)
 assert np.max(abs(mat.imag))<1.e-9
 return mat.real
def dense(z,n):
 v=np.zeros(n)
 for i,b in z.items():v[int(i)]=b
 return v
def test(d,allcases):
 k,x=axis(d,60*d+1)
 out={}
 for cut,g in allcases.items():
  key=min(g,key=lambda z:g[z]['upper'])
  tag,swap=key.split('/')
  l=sum(k<=float(cut)+1.e-12)
  A=np.concatenate([evolve(r['ref'],d,x[:l],i)-evolve(tag,d,x[:l],3-i if swap=='1' else i) for i in (1,2)])
  z=g[key]
  p=dense(z['weights'],l);p/=p.sum()
  w=dense(z['dual'],len(A));w/=max(1,np.sum(abs(w)))
  val=A@p
  upper=float(np.max(abs(val)));lower=max(0.,float(np.min(w@A)))
  print(d,cut,key,lower,upper,abs(upper-z['upper']),flush=True)
  assert abs(upper-z['upper'])<5.e-10 and abs(lower-z['lower'])<5.e-10
  out[cut]=dict(key=key,upper=upper,lower=lower,history=val.tolist())
 return out
if __name__=='__main__':
 sol=json.loads(Path('fixed.json').read_text())
 Path('fixed_checks.json').write_text(json.dumps({d:test(int(d),g) for d,g in sol.items()}))

from resonance import *
def norm(x):return sqrt(sum(abs(q)**2 for q in x))
def inner(x,y):return sum(a*b for a,b in zip(x,y))
def solve_linear(M,z,v):
 n=len(v)
 y=[list(r)+[q] for r,q in zip(M,v)]
 for j in range(n):
  y[j][j]-=z
 for j in range(n):
  k=max(range(j,n),key=lambda k:abs(y[k][j]))
  y[j],y[k]=y[k],y[j]
  for i in range(j+1,n):
   w=y[i][j]/y[j][j]
   for r in range(j+1,n+1):y[i][r]-=y[j][r]*w
 x=[0j]*n
 for i in reversed(range(n)):x[i]=(y[i][-1]-inner(y[i][i+1:n],x[i+1:]))/y[i][i]
 return x
def eigenpair(M,z):
 v=[1+0j]+[0j]*(len(M)-1)
 for _ in range(13):
  v=solve_linear(M,z,v)
  s=norm(v);v=[q/s for q in v]
  u=[inner(r,v) for r in M]
  z=sum(x.conjugate()*y for x,y in zip(v,u))
  err=norm([y-z*x for x,y in zip(v,u)])
  if err<1e-12:break
 assert err<1e-10
 return v,z,err
def propagator(q,f):
 n=len(f);k=tau/n
 # Ordinary harmonics with even spatial index, alternating harmonics with odd spatial index.
 d=[]
 for j in range(n):
  l=lam(q+j*k);d.append(l if j%2==0 else C-l)
 I=[[float(i==j) for j in range(2*n)] for i in range(2*n)]
 a,b=I[:n],I[n:]
 for t in range(4):
  # The coefficient at transverse parity +1 contains both even and odd Fourier components.
  vals=[fp(sum(r[t])) for r in f]
  coeff=[sum(x*cos(i*j*k) for i,x in enumerate(vals))/n for j in range(n)]
  m=[[.04*coeff[(i-j)%n]+((2-.04*d[i]) if i==j else 0.) for j in range(n)] for i in range(n)]
  a,b=[[inner(row,c)-w for c,w in zip(zip(*a),old)] for row,old in zip(m,b)],a
 return [[(-1)**j*v for v in r] for j,r in enumerate(a+b)]
def main():
 n=40; k=tau/n
 r=resonant(n);out=[]
 prep=prepare(n)
 for phi in [.0125,.025,.05,-.05]:
  _,f=prep(phi)
  for label,q in [('resonant',r['q']),('periodic',k*27/160),('detuned',r['q']+.001)]:
   if phi!=.05 and label!='resonant':continue
   M=propagator(q,f)
   for s in [1,-1]:
    if s==-1 and label=='detuned':continue
    mu=cmath.exp(1j*angle(lam(q)))
    v,z,err=eigenpair(M,mu*(1+s*abs(phi)*r['real_splitting']))
    w,zw,ew=eigenpair(list(zip(*M)),z+1e-10)
    cond=1/abs(inner(v,w))
    assert abs(z-zw)<1e-10
    record=dict(phi=phi,label=label,sign=s,q=q,modulus=abs(z),growth_per_block=log(abs(z)),phase_delta=cmath.phase(z/mu),condition=cond,residual=max(err,ew))
    out.append(record)
    print(label,s,phi,log(abs(z)),cond,max(err,ew))
 Path('eigen.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()

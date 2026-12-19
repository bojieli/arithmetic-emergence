from run import *
import subprocess,tempfile
def inverse(A):
 n=len(A)
 M=[r+[int(i==j) for j in range(n)] for i,r in enumerate(A)]
 for i in range(n):
  p=max(range(i,n),key=lambda j:abs(M[j][i]))
  M[i],M[p]=M[p],M[i]
  M[i]=[t/M[i][i] for t in M[i]]
  for j in range(n):
   if j!=i:M[j]=[s-M[j][i]*t for s,t in zip(M[j],M[i])]
 return [r[n:] for r in M]
def roots(l,prop):
 a=lambda z:z**5-5*z**3+(5+K)*z-2*(1+K)+l/1.5
 xs=[3*cmath.exp(1j*(.13+i)*math.tau/5) for i in range(5)]
 for _ in range(45):xs=[x-a(x)/math.prod(x-y for j,y in enumerate(xs) if j!=i) for i,x in enumerate(xs)]
 assert max(abs(a(x)) for x in xs)<1e-10
 out=[]
 for x in xs:
  y=cmath.sqrt(x*x-4)
  pair=[(x+y)/2,(x-y)/2]
  if prop and abs(x.imag)<1e-10 and abs(x.real)<2:
   out.insert(0,max(pair,key=lambda v:v.imag))
  else:
   out.append(min(pair,key=abs))
 assert all(abs(v)<.9999 for v in out[int(prop):])
 if prop:assert abs(abs(out[0])-1)<1e-11 and out[0].imag>0
 return out
def bases():
 s=2+h*h*(fp(U[0])+fp(U[1]))/2
 t=h*h*(fp(U[0])-fp(U[1]))/2
 out=[]
 for parity in [1,-1]:
  for sign in [1,-1]:
   for sign2 in [1,-1]:
    u=sign2*math.sqrt(2+t*t+sign*math.sqrt(2+4*t*t+parity*float(z0)))
    l=(s-u)/h**2
    lam=l if parity==1 else C-l
    e=temporal(l,parity)
    basis=e+[0]*4 if parity==1 else [0]*4+e
    live=abs(lam-float(l0))<1e-9
    if live:lam=float(l0)
    out.append((lam,basis,roots(lam,live),live))
 for i,(_,a,_,_) in enumerate(out):
  for j,(_,b,_,_) in enumerate(out):
   assert abs(sum(u.conjugate()*v for u,v in zip(a,b))-int(i==j))<1e-8
 return sorted(out,key=lambda x: not x[-1])
def boundaries():
 eig=bases()
 mode=eig[0][2][0]
 B=[[0j]*40 for _ in range(40)]
 V=[0j]*40
 take=[]
 for j,(lam,vec,rs,live) in enumerate(eig):
  inv=inverse([[r**(-i) for r in rs] for i in range(5)])
  out=[[sum(rs[q]**k*inv[q][p] for q in range(5)) for p in range(5)] for k in range(6)]
  if live:take.append([inv[0][p]*x.conjugate() for p in range(5) for x in vec])
  for i in range(5):
   for k,weight in [(5-i,1.5)]+([(1,1.5*K)] if i==0 else []):
    for a,x in enumerate(vec):
     m=8*i+a
     if j==0:V[m]-=x*weight*(mode**(-k)-sum(out[k][p]*mode**p for p in range(5)))
     for p in range(5):
      for b,y in enumerate(vec):B[m][8*p+b]+=weight*x*y.conjugate()*out[k][p]
 assert len(take)==2
 return B,V,take,mode
def taper(x):
 z=min(4*x,4*(1-x),1)
 return z**3*(10-15*z+6*z*z)
def calc():
 B,V,take,mode=boundaries()
 print('mode',mode,'aperture exponent',nu,flush=True)
 def fmt(z):return str(z.real)+' '+str(z.imag)+'\n'
 angles=cmath.exp(-1j*theta)
 config=f'{H}\n'+fmt(angles)+''.join(fmt(z) for a in B for z in a)+''.join(map(fmt,V))+''.join(fmt(z) for row in take for z in row)
 samples=20000
 integ=sum(taper((i+.5)/samples)/(1+(i+.5)/samples) for i in range(samples))/samples
 settings=[(5000,0),(5000,1),(10000,1),(20000,1),(40000,1),(80000,1),(40000,-1),(40000,.5)]
 with tempfile.TemporaryDirectory() as t:
  exe=Path(t)/'layer'
  subprocess.run(['c++','-std=c++17','-O3','layer.cpp','-o',exe],check=True)
  data=config+''.join(f'{n} {a}\n' for n,a in settings)
  lines=subprocess.check_output([exe],input=data,text=True).splitlines()
 rows=[]
 for (n,s),line in zip(settings,lines,strict=True):
  vv=list(map(float,line.split()))
  z=[complex(x,y) for x,y in zip(vv[::2],vv[1::2])]
  t,u,r,v=z
  r-=sum(x*y*mode**i for i in range(5) for x,y in zip(take[0][i*8:(i+1)*8],e0))
  expected=math.cosh(nu*integ*s);corr=math.sinh(nu*integ*s)
  row=dict(N=n,scale=s,first=abs(t),second=abs(u),reflected=abs(r),converted=abs(v),flux=abs(t)**2-abs(u)**2+abs(r)**2-abs(v)**2,
           expect=expected,expect_second=corr,error=abs(t)/expected-1,error_second=abs(u)/abs(corr)-1 if s else None,values=vv)
  print(row,flush=True)
  rows.append(row)
 Path('slab.json').write_text(json.dumps(rows,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':calc()

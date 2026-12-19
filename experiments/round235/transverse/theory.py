from basis import *
def carrier(n,r,p):
 h=.2/n;k=K0/n**2;w=W-k
 s,v=eig(r,p*h);lam=k*s+4*w*sin(2.5*p*h)**2
 return lam,v
def velocity(n,r,p,lam,v):
 t=.2*p/n;k=K0/n**2;w=W-k
 slope=(.2/n)*(2*k*sum(x*x*sin(t+2*pi*r*i/5) for i,x in enumerate(v))+10*w*sin(5*t))
 A,B,C1,D1=1.,0.,0.,1.;dA,dB,dC,dD=0.,0.,0.,0.
 for f in fp:
  g=2+.04*(f-lam)
  dA,dB,dC,dD=g*dA-.04*A-dC,g*dB-.04*B-dD,dA,dB
  A,B,C1,D1=g*A-C1,g*B-D1,A,B
 theta=math.acos(.5*(A+D1))
 return -(.5*(dA+dD))*slope*n/(.8*sin(theta))
def simulate(n,r,p,L,T):
 h=.2/n;k=K0/n**2;w=W-k;Q=2*pi/L
 lam,v=carrier(n,r,p)
 ell=axial(Q*h,k,w)
 E=interaction(r,p*h,v,k);Ew=interaction(0,Q*h,[1/sqrt(5)]*5,k)
 F=[2*D(ell)*z for z in (lam,E)] if r else [2*D(ell)*D(lam)*D(lam+ell)*z for z in (lam+ell,E+Ew)]
 theta,za,_=matrix(lam);_,zb,_=matrix(ell)
 aa=1.+0j;bb=1.;ap=za;bp=zb.real;u=up=0j
 m=round(T/h);factors=[2+.04*(f-lam) for f in fp];background=[2+.04*(f-ell) for f in fp];other=[2+.04*(f-lam-ell) for f in fp]
 signal=[];bare=[]
 for j in range(m):
  i=j%4
  u,up=other[i]*u-up+.04*bb*aa,u
  aa,ap=factors[i]*aa-ap,aa
  bb,bp=background[i]*bb-bp,bb
  if j>=m-4:
   z=.04*(k*sin(Q*h)+5*w*sin(5*Q*h))*(aa.conjugate()*u).imag/za.imag
   bare=[y*z for y in F]
   signal.append([v/(beta*W*Q*kernel((j+1)*h,c*Q,0.)) for v in bare])
 return dict(r=r,n=n,L=L,p=p,T=T,v=velocity(n,r,p,lam,v),raw=bare,end=signal[-1],avg=[sum(z)/4 for z in zip(*signal)],continuum=[alpha/beta*continuum(r,p,Q,T,l) for l in (0,1)])
def calculate():
 rows=[]
 for r in (0,1,2):
  mu=K0*eig(r,0.)[0]
  for frac in ((1.,) if not r else (0.,.2,.4,.6,.8,.95)):
   p=frac*sqrt(mu/(W*(1-frac**2))) if r else 1.
   for L in (160,320,640,1280,2560):
    for n in (1,2,4,8,16,32,64,128,256):
     rows.append(dict(fraction=frac,target=[1.,1.-frac**2],**simulate(n,r,p,L,L/10)))
 return dict(rows=rows,check=[dict(m=m,**simulate(1,r,m*2*pi/20,20,T)) for r in (0,1,2) for m in (2,4) for T in (8,16)])
if __name__=='__main__':
 Path('predictions.json').write_text(json.dumps(calculate(),indent=2)+'\n')

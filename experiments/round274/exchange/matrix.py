import math,cmath,json
from pathlib import Path
from math import pi,cos,sin,sqrt
K0=.20890894205034952;W=1+K0;C=12*W
fp=[.2*math.log(x)-.8 for x in (84.79318771573914,35.209983648649875,35.209983648649875,84.79318771573914)]
a=1+.04*fp[0];e=(1.,a,a,1.);rho=.25*(1+1/a)**2
alpha=rho*(1+a*a)/2;beta=rho*(1+a**3)/2;c=sqrt(alpha*W)
def eig(r,t):
 if r==0:return 4*sin(.5*t)**2,[1/sqrt(5)]*5
 M=[[0.]*5 for _ in range(5)]
 U=[[float(j==i) for j in range(5)] for i in range(5)]
 for i in range(5):
  M[i][i]=4-2*cos(t+2*pi*r*i/5)
  M[i][(i-1)%5]=M[i][(i+1)%5]=-1.
 for _ in range(120):
  b,i,j=max((abs(M[i][j]),i,j) for i in range(5) for j in range(i))
  if b<1e-15:break
  phi=.5*math.atan2(2*M[i][j],M[j][j]-M[i][i])
  s=sin(phi);z=cos(phi)
  for row in M+U:row[i],row[j]=z*row[i]-s*row[j],s*row[i]+z*row[j]
  for k in range(5):
   M[i][k],M[j][k]=z*M[i][k]-s*M[j][k],s*M[i][k]+z*M[j][k]
 h=min(range(5),key=lambda i:M[i][i])
 v=[row[h] for row in U]
 if v[0]<0:v=[-x for x in v]
 err=max(abs((4-2*cos(t+2*pi*r*i/5)-M[h][h])*x-v[i-1]-v[(i+1)%5]) for i,x in enumerate(v))
 assert err<1e-12 and min(v)>0
 return M[h][h],v
def axial(t,k,w):return 4*k*sin(t/2)**2+4*w*sin(5*t/2)**2
def interaction(r,t,v,k):
 return k*sum(g*((v[i]-v[(i+d)%5])**2+4*v[i]**2*sin(d*(t+2*pi*r*i/5)/2)**2) for i in range(5) for d,g in [(1,.8),(4,.2)])
def matrix(z):
 A,B,U,V=1.,0.,0.,1.;dA,dB,dU,dV=0.,0.,0.,0.
 for f,h in zip(fp,e):
  t=2+.04*(f-z);g=.08*z*h
  dA,dB,dU,dV=t*dA+g*A-dU,t*dB+g*B-dV,dA,dB
  A,B,U,V=t*A-U,t*B-V,A,B
 theta=math.acos(.5*(A+V))
 return theta,complex((cos(theta)-A)/B,-sin(theta)/B),.5*(dA+dV)/(sin(theta)*theta)
def D(z):return 1-z/C
def sinc(x):return sin(x)/x if x else 1.
def kernel(t,w,s):
 return .5*t*sum(cos((s+h*w)*.5*t)*sinc((s-h*w)*.5*t) for h in (-1,1))
def continuum(r,p,Q,T,blend):
 mu=K0*eig(r,0.)[0];w=sqrt(alpha*mu+c*c*p*p)
 b=c*Q;u=math.hypot(w,b)
 F=2*(mu if blend else mu+W*(p*p+(0 if r else Q*Q)))
 phase=beta*F*(kernel(T,b,u-w)-kernel(T,b,u+w))/(2*u)
 return phase/(w*kernel(T,b,0.))
def one(n,r,m,size,times):
 Q=2*pi/size;p=m*Q
 t=p*.2/n;h=Q*.2/n
 k=K0/n**2;w5=W-k
 s,v=eig(r,t);lam=k*s+4*w5*sin(2.5*t)**2
 ell=axial(h,k,w5)
 E=interaction(r,t,v,k);Ew=interaction(0,h,[1/sqrt(5)]*5,k)
 F=[2*D(ell)*z for z in (lam,E)] if r else [2*D(lam)*D(ell)*D(lam+ell)*z for z in (lam+ell,E+Ew)]
 theta,za,_=matrix(lam);_,zb,_=matrix(ell)
 omega=n*theta/.8
 aa=1.+0j;bb=1.;ap=za;bp=zb.real;u=up=0j
 out=[]
 for j in range(int(max(times)*5*n)):
  f=fp[j%4]
  u,up=(2+.04*(f-lam-ell))*u-up+.04*bb*aa,u
  aa,ap=(2+.04*(f-lam))*aa-ap,aa
  bb,bp=(2+.04*(f-ell))*bb-bp,bb
  if j+1 in [int(T*5*n) for T in times]:
   T=(j+1)/(5*n)
   norm=omega*kernel(T,c*Q,0.)
   vals=[F[l]*(u/aa).imag/norm for l in (0,1)]
   pred=[continuum(r,p,Q,T,l) for l in (0,1)]
   out.append(dict(ref=n,r=r,m=m,T=T,p=p,Q=Q,omega=omega,lam=lam,ell=ell,F=F,v=v,za=[za.real,za.imag],zb=zb.real,carrier=[aa.real,aa.imag],
         sideband=[[f*u.real,f*u.imag] for f in F],phase=[f*(u/aa).imag for f in F],H=vals,continuum=pred,error=[x-y for x,y in zip(vals,pred)],ratio=vals[1]/vals[0],ratio_error=abs(vals[1]/vals[0]-F[1]/F[0]),
         neutral_ratio=4*k/(k+25*w5)))
 return out
def fast(chi,r):
 z=4*W*sin(.5*chi)**2
 value=matrix(z)[2]
 return value if r else value*D(z)**2
def calculate():
 data=[];fixed=[];check=[]
 for r in (0,1,2):
  for n in (1,2,4,8,16,32,64,128,256):
   for m in (1,2,4,8,16,32,64,128,256,512,1024):
    if 2*pi*m/160/n<=1.30:data+=one(n,r,m,160,[16,32])
   if n>=8:
    for j in (16,32):
     for q in one(n,r,n*j,160,[16,32]):
      q['chi']=2*pi*j/160;q['target']=fast(q['chi'],r)
      fixed.append(q)
  for m in (2,4):check+=one(1,r,m,20,[8,16])
 return dict(data=data,fixed=fixed,check=check)
if __name__=='__main__':
 result=calculate()
 Path('predictions.json').write_text(json.dumps(result,indent=2)+'\n')
 print('forecast count',len(result['data']),len(result['fixed']))

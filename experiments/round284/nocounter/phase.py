import cmath,json
from math import *
from pathlib import Path
M=.3006716653840582
K0=.20890894205034952;Kx=.1562399186263294
C=12*(1+K0)
th=2*pi/5;G=.032
L1=2*Kx*(1-cos(th));L2=2*Kx*(1-cos(2*th))
a2=1.0000092692679048;a3=1.0017763368134887
w=sqrt(a2*L1);m=sqrt(a2*L2)
def gain(t):return -.8+.2*log(35.209983648649875 if t%4 in (1,2) else 84.79318771573914)
def transfer(L,deriv=0.):
 a,b,c,d=1.,0.,0.,1.
 da,db,dc,dd=0.,0.,0.,0.
 for t in range(4):
  f=2+.04*(gain(t)-L);e=1+.04*gain(0) if t in (1,2) else 1.
  dx=.08*e*deriv
  da,db,dc,dd=f*da-dc+dx*a,f*db-dd+dx*b,da,db
  a,b,c,d=f*a-c,f*b-d,a,b
 ang=acos((a+d)*.5)
 return complex(cos(ang)-a,-sin(ang))/b,(da+dd)/(2*sin(ang)*ang)
def slopes(d,scalar):
 beta=.9;p=sqrt(L1/(1+K0))*beta/sqrt(1-beta**2)
 def slope(p):
  x=.2*p/d;K=K0/d**2;H=1+K0-K
  L=L1/d**2+2*K*(1-cos(x))+2*H*(1-cos(5*x))
  short=L1/d**2+2*K*(.8*(1-cos(x))+.2*(1-cos(4*x)))
  return transfer(L,L*(1-L/C)**2 if scalar else short)[1]
 return slope(p)/slope(0.)
def harmonic(A,t):
 return G*a3*(L1+.5*L2)*A*A*(cmath.exp(-2j*w*t)-cos(m*t)+2j*w/m*sin(m*t))/(4*(m*m-4*w*w))
def solve(A,phi,d,scalar,g):
 count=1 if scalar else 5
 carrier=[A*cmath.exp(1j*(th*i+phi)) for i in range(5)]
 prev=transfer(L1/d**2)[0]
 unit=[cmath.exp(1j*th*z) for z in range(count)]
 q=[[(x*f).real for x in carrier] for f in unit]
 p=[[(x*f*prev).real for x in carrier] for f in unit]
 k=Kx/d**2
 def lap(v):return [k*(2*x-v[j-1]-v[(j+1)%5]) for j,x in enumerate(v)]
 def filt(v):return [x-L/C for x,L in zip(v,lap(v))]
 for t in range(20*d):
  n=[fsum(x)/count for x in zip(*q)]
  c=[[a-b for a,b in zip(row,n)] for row in q]
  s=filt(n);b=[x/sqrt(1+x*x) for x in s]
  N=[0.]*5;D=[[0.]*5 for _ in range(count)]
  for i in range(5):
   for j in (i-1,(i+1)%5):
    ds=s[i]-s[j]
    E=0.
    for z in range(count):
     dc=c[z][i]-c[z][j];E+=dc*dc/count
     D[z][i]+=k*(b[i]+b[j])*dc
    N[i]+=k*((b[i]+b[j])*ds+.5*(1-b[i]**2)**1.5*(ds*ds+E))
  N=filt([g*x-y**5/d**4 for x,y in zip(N,s)])
  for z in range(count):
   L=lap(q[z])
   for j in range(5):
    x=q[z][j];p[z][j]=2*x-p[z][j]+.04*(gain(t)*x-L[j]+N[j]+g*D[z][j])
  p,q=q,p
 return fsum(q[0])/5,sum(x*cmath.exp(-2j*(th*i+phi)) for i,x in enumerate(q[0]))/5
def run(A,d,scalar):
 mu=G*a3*L1*A*A*4
 pred=harmonic(A,4)
 vals=[solve(A,pi*r/4,d,scalar,G) for r in range(8)]
 vac=solve(A,0.,d,scalar,0.)
 h=sum(v[1] for v in vals)/8
 return dict(slope=slopes(d,scalar),mean=fsum(v[0] for v in vals)/8,mean_prediction=mu,mean_err=max(abs(v[0]/mu-1) for v in vals),
    second=[h.real,h.imag],target=[pred.real,pred.imag],harm_err=max(abs(v[1]/pred-int(scalar)) for v in vals),
    harmonic_ratio=abs(h/pred),phase_spread=max(abs(v[1]-h)/abs(pred) for v in vals),vacuum=abs(vac[1]/pred))
if __name__=='__main__':
 data={}
 for scalar in (True,False):
  for amp in (.01,.05):
   for d in (1,2,4,8,16,32,64):
    key=f'{int(scalar)}/{amp}/{d}';r=run(amp*sqrt(M),d,scalar);data[key]=r
    print(key,*(round(r[k],10) for k in ('mean_err','harm_err','phase_spread','vacuum','slope')))
 Path('phase.json').write_text(json.dumps(data,indent=1))

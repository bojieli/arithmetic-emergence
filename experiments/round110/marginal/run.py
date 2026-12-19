import math,json
from decimal import Decimal as D,getcontext
from pathlib import Path
getcontext().prec=65
h=D('.2');k=D('.20890894205034952')
def bisect(f,a,b):
 for _ in range(230):
  m=(a+b)/2
  if f(m)>0:b=m
  else:a=m
 return (a+b)/2
def orbit(h):
 r=bisect(lambda x:x+2-1/x+h*h*x.ln()/5,D('.1'),D('.9'))
 def threshold(C):
  a=r+h*h*(C+D('.2'))
  return a*(a+h*h*r.ln()/5)-1
 critical=bisect(threshold,D(0),D(50))
 return r,critical
r,critical=orbit(h)
def amplitude(C):return (5*(1+C+(r-1)/h**2)).exp()
def trace(C,l):
 a=2+(r-1)+(C+1/D(5)-l)*h*h
 b=a+h*h*r.ln()/5
 def run(x,y):
  for t in (a,b,b,a):x,y=t*x-y,x
  return x,y
 return run(D(1),D(0))[0]+run(D(0),D(1))[1]
def forecast(W,ax,N):
 C=4*W*(1+k)
 l=D(0) if N==0 else 4*D(str(ax))*(k*D(str(math.sin(math.pi/N)))**2+D(str(math.sin(5*math.pi/N)))**2)
 t=trace(C,l)
 rate=math.acosh(abs(float(t/2)))/.8 if abs(t)>2 else 2*math.asin(math.sqrt(float((2-t)/4)))/.8
 return dict(N=N,trace=float(t),unstable=abs(t)>2,rate=rate,speed=rate*N*.2/math.tau if N and abs(t)<=2 else None)
def direct(W,ax,N,eps=1e-5):
 # Two transverse checker parities per axial site, uniform over counters.
 n=N or 10
 wave=[math.cos(math.tau*i/n) if N else 1. for i in range(n)]
 A=float(amplitude(4*W*(1+k)))
 wa=float(ax);wt=float(W)-wa
 k0=float(k)
 def sim(slot,e):
  def seed(j):return [[A*((-1)**(i+s)+e*wave[i]*(j==slot)) for i in range(n)] for s in range(2)]
  u,v=seed(0),seed(1)
  for _ in range(4):
   for s in range(2):
    for i,x in enumerate(u[s]):
     l=wa*sum(b*(2*x-u[s][(i-j)%n]-u[s][(i+j)%n]) for j,b in [(1,k0),(5,1)])+2*wt*(1+k0)*(x-u[1-s][i])
     v[s][i]=2*x-v[s][i]+.04*(x*(.2*math.log(abs(x))-1)-l)
   u,v=v,u
  w=(u,v)[slot]
  return math.fsum((w[0][i]+w[1][i])*wave[i] for i in range(n))/(2*A*math.fsum(x*x for x in wave))
 return sum((sim(j,eps)-sim(j,-eps))/(2*eps) for j in (0,1))
out=dict(r=str(r),critical=str(critical),Kstar=str(critical/12-1),K=str(k),offset=str(12*(1+k)-critical),sets=[])
for name,d,W in [('fixed',d,D(d)) for d in range(2,7)]+[('normalized',d,D(3)) for d in range(2,7)]+[('detune',3,3+D(e)) for e in ('-.001','-.000001','.000001','.001')]+[('shortExtra',4,D(4)),('lockedExtra',4,D(3)),('weakExtra',4,D('3.0000001'))]:
 ax=W/d if 'Extra' not in name else D(1)
 rows=[]
 for n in (0,100,400,1600,6400):
  v=forecast(W,ax,n)
  if n in (0,100,400,1600) or name=='fixed' and d in [2,3,4]:
   v['nonlinear']=direct(W,ax,n);v['error']=abs(v['nonlinear']-v['trace'])
  rows.append(v)
 print(name,d,rows[0]['trace'],rows[0]['rate'],rows[-1]['speed'],max(x.get('error',0) for x in rows),flush=True)
 out['sets'].append(dict(name=name,d=d,W=str(W),A=str(amplitude(4*W*(1+k))),modes=rows))
out['step']=[(str(x),str(orbit(x)[1]),str(orbit(x)[1]/(4*(1+k)))) for x in map(D,['.15','.18','.2','.22','.24'])]
Path('results.json').write_text(json.dumps(out,indent=1))

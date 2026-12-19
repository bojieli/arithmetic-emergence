from decimal import Decimal as D,getcontext
from functools import cache
from pathlib import Path
import math,json
getcontext().prec=58
K=D('.20890894205034952');C=12*(1+K);h=D('.2')
eta=1+h*h*(D('.2')*D('84.79318771573914').ln()-D('.8'))
g0,g1=2/(1+eta),2*eta/(1+eta)
H=((1/g0+1/g1)/2)**2
def avg(f):return (f(g0)+f(g1))/2
@cache
def band(r):
 if r==0:return D(0),[D(1)]*5
 if r==-1:
  c=(D(5).sqrt()-1)/4;q=-(D(5).sqrt()+1)/4
  return 2-2*c,[D(1),c,q,q,c]
 p=(D(5).sqrt()-1)/4;q=-(D(5).sqrt()+1)/4
 c=[1,p,q,q,p]
 v=[D(1)]*5
 def apply(v):return [(4-2*c[r*i%5])*v[i]-v[i-1]-v[(i+1)%5] for i in range(5)]
 for j in range(1100):
  nxt=[8*x-y for x,y in zip(v,apply(v))]
  v=[x/nxt[0]for x in nxt]
 if max(abs(z-v[i]*apply(v)[0])for i,z in enumerate(apply(v)))>D('1e-45'):raise ValueError('band')
 return apply(v)[0],v
def sine(x):
 a=s=x
 for i in range(2,60,2):
  a*=-x*x/(i*(i+1));s+=a
 return s
def axial(d,p):
 eps=1/D(d);k=eps*p;kl=K*eps**2
 return 4*(kl*sine(k/2)**2+(1+K-kl)*sine(5*k/2)**2)
@cache
def momentum(d,r):
 a=D(0);b=D('.2');target=D('.35')-K*band(r)[0]
 for _ in range(160):
  m=(a+b)/2
  if axial(d,m)*d*d<target:a=m
  else:b=m
 assert abs(axial(d,m)*d*d-target)<D('1e-45')
 return m
def omega(d,lam,r,phi,beta,gamma,static=False,power=3):
 def stiffness(g):
  y=phi*(1 if static else g)
  B=y/(1+y*y).sqrt()
  delta= -2*gamma*B*lam
  return lam+delta if r>0 else lam+(1-lam/C)**2*(delta+power*beta*(y/d)**(power-1))
 x=1+eta-h*h*stiffness(g0);y=1+1/eta-h*h*stiffness(g1)
 tr=(x*y-2)**2-(x-y)**2-2
 if lam==0 and (r or not beta or not phi):return D(0)
 z=((2-tr)/4).sqrt();term=total=z
 for i in range(1,75):
  term*=z*z*(2*i-1)**2/(2*i*(2*i+1));total+=term
 return total*d/(2*h)
def leading(phi,beta,gamma,static):
 def field(g):return phi*(1 if static else g)
 a=H*avg(lambda g:g*g*(1-2*gamma*field(g)/(1+field(g)**2).sqrt()))
 m=3*beta*H*avg(lambda g:g*g*field(g)**2)
 return a,m
def run():
 rows=[]
 for static in [False,True]:
  for d in [1,2,4,8,16,32,64,128,256,1024]:
   for beta in [0,1]:
    for gamma in [D('.001'),D('0')]:
     for phi in map(D,['0','.0001','-.0001','.001','-.001','.01','-.01','.03','-.03']):
      A,ms=leading(phi,beta,gamma,static)
      vacA=H*avg(lambda g:g*g)
      for r in [0,1,2,-1]:
       b=K*band(r)[0]
       vals={}
       for key in ('0','.025','.05','.1','.2','matched'):
        p=momentum(d,r) if key=='matched' else D(key)
        lam=b/(d*d)+axial(d,p)
        z=omega(d,lam,r,phi,beta,gamma,static)
        z0=omega(d,lam,r,D(0),beta,gamma,static)
        if key=='0':rest=z;base=z0
        scaled=(z*z-rest*rest)/(z0*z0-base*base) if p else None
        expected=A*(b+25*(1+K)*p*p)+(0 if r>0 else ms)
        vals[key]=[float(p),float(z),float(z/z0) if z0 else None,float(scaled.sqrt()) if p else None,float(z*z-expected)]
       rows.append(dict(static=static,d=d,beta=beta,gamma=float(gamma),phi=float(phi),r=r,pred_speed_ratio=float((A/vacA).sqrt()),gap2=float(ms),modes=vals))
 Path('spectra.json').write_text(json.dumps(rows,separators=(',',':')))
if __name__=='__main__':run()

import sys, numpy as np
from math import pi,gamma,factorial,sqrt
from scipy.stats import qmc
from scipy.special import ndtri
from scipy.optimize import brentq
sys.path.insert(0,'../../round352/dimension')
from study import K,m,a,b,coeff,profile,coeffs,speed
R0=8.;om0=1/8
labels='point mono density totalEnergy normSq pow2 pow5 plus2 plus5 minus5'.split()
def axes(d,level):
 p=ndtri(qmc.Sobol(d,scramble=True,seed=9781+level).random_base2(level))
 return p/np.linalg.norm(p,axis=1)[:,None]
def symbol(d,V,r):
 p=r[:,None]*V
 t=4*np.sin(2.5*p)**2
 y=(1+K)*t*(1+t/12+t*t/90)
 dy=(1+K)*10*np.sin(5*p)*(1+t/6+t*t/30)
 for j,q in enumerate(coeffs):
  a0=1-5*(j-3)
  y+=4*K*q*np.sin(.5*a0*p)**2/78125
  dy+=2*K*q*a0*np.sin(a0*p)/78125
 y=y.sum(axis=1)*(3/d);dy=(dy*V).sum(axis=1)*(3/d)
 t=.04*y*(1+y*(-b+y*(a-.00004*y)))
 dt=.04*dy*(1+y*(-2*b+y*(3*a-.00016*y)))
 return t*(m-2-t)*(2*m-(m+2)*t+t*t),2*(m-2*t)*(m-2-m*t+t*t)*dt
def shell(d,V,om):
 s=4*np.sin(om/2)**2
 r=np.full(len(V),om/speed(d))
 for _ in range(3):
  y,dy=symbol(d,V,r)
  r-=(y-s)/dy
 y,dy=symbol(d,V,r)
 assert np.max(abs(y/s-1))<1e-13 and np.min(dy)>0
 area=2*pi**(d/2)/gamma(d/2)
 w=pi*area/(2*pi)**d/om*r**(d-1)/dy
 return r,w
def currents(d,R,x,e,harmonic=1):
 # v is the coefficient of cos(Ωt), divided by the relative width amplitude e/2
 z=np.exp(-x/2)
 if not e:
  mono=z
  dens=-x*z
  tot=-x*(1+2/d-x/d)*z
  norm2=-x/2*np.exp(-x/4)
  def local(q):
   f=(R0/R)**(d*(q-1))*q**(-d/2)/q
   return -f*(d*(q-1)+x/q)*np.exp(-x/(2*q))
 else:
  cosine=np.cos(np.arange(128)*2*pi/128)
  u=1+e*cosine
  # Expand the spatial Fourier factor in x, retaining exact time variation.
  def harm(q,pow0,extra):
   vals=[]
   for i in range(15):
    y=(np.expm1((pow0+i)*np.log(u)) if extra==0 else u**i*e*cosine/2)
    vals.append(4/e*np.mean(np.cos(np.arange(128)*2*pi*harmonic/128)*y)*(-.5/q)**i/factorial(i))
   return np.polynomial.polynomial.polyval(x,vals)
  mono=harm(1,0,1)
  dens=harm(1,0,0)
  tot=dens-x/d*harm(1,1,0)
  norm2=harm(2,0,0)
  def local(q):
   return (R0/R)**(d*(q-1))*q**(-d/2)/q*harm(q,-d*(q-1)/2,0)
 z2,z5=local(2),local(5)
 return np.array([np.ones_like(x),mono,dens,tot,norm2,z2,z5,dens+z2,dens+z5,dens-z5])
def series(d,level):
 V=axes(d,level)
 out={};err=0.
 for k in range(3,19):
  om=2.**(-k)
  r,w=shell(d,V,om)
  baseline=pi*profile(d,coeff(d,0),4*np.sin(om/2)**2)/om
  err=max(err,abs(np.mean(w)/baseline-1))
  for broad in (0,1):
   R=R0*(sqrt(om0/om) if broad else 1.)
   for e in (0.,.2):
    v=currents(d,R,(R*r)**2,e)
    out[broad,e,k]=(w*v*v).mean(axis=1)
 return out,err
def node(d,V,e,strength):
 def calc(om,harmonic=1):
  r,w=shell(d,V,harmonic*om)
  v=currents(d,R0,(R0*r)**2,e,harmonic)
  src=v[2]-strength*v[6]
  return np.average(src,weights=w),np.mean(w*src**2),np.mean(w*v[2]**2)
 if calc(.04)[0]*calc(.28)[0]>0:return ['unbracketed',calc(.04)[0],calc(.28)[0]]
 om=brentq(lambda f:calc(f)[0],.04,.28,xtol=1e-15)
 _,s,n=calc(om)
 second=2*np.sin(2*om)/np.sin(om)*calc(om,2)[1]/n if e and 2*om<.28 else 'NA'
 return om,s/n,calc(om*.99)[1]/n,calc(om*1.01)[1]/n,second
if __name__=='__main__':
 with open('spectra.txt','w') as f:
  print('D broad varianceAmplitude exponentOfInverseFrequency',*labels,file=f)
  for d in range(2,6):
   p,old=series(d,9);q,err=series(d,11)
   change=max(np.max(abs(p[key]/q[key]-1)) for key in p)
   print('D angularComparison bareShellComparison',d,change,err)
   assert change<1e-7 and err<1e-8
   for key,v in q.items():print(d,*key,*v,file=f)
   for broad in (0,1):
    for e in (0.,.2):
     s=np.log2(q[broad,e,17]/q[broad,e,18])
     print('D broad e slopes',d,broad,e,*('%.6g'%x for x in s))
     assert abs(s[2]-(d-1 if broad else d+1))<1e-4
     assert abs(s[8]-(d-1 if broad else d-3))<1e-4
    if d==3:
     for k in (3,6,9,12,18):
      y=q[broad,0.,k]
      print('3D broad k density pow2 pow5 plus2 plus5 mono',broad,k,*('%.8g'%y[i] for i in [2,5,6,7,8,1]))
 for e in (0.,.2):
  for strength in (1.,.2):
   for l in (9,11):
    print('node e strength level angularFrequency P1 P1Minus1pct P1Plus1pct P2',e,strength,l,*node(3,axes(3,l),e,strength))

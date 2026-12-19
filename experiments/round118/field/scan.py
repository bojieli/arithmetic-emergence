from test import *
from math import sin,pi,log
import cmath
def disc(x,e,P,law):return transfer(x,e,P,law)[1]
def search(e,P,law):
 def f(x):return disc(x,e,P,law)
 x=D('.00030571')
 h=D('1e-12')
 for j in range(7):
  a,b,c=f(x-h),f(x),f(x+h)
  x+=h*(a-c)/2/(a+c-2*b)
 z=dict(e=float(e),phi=float(P),law=law,peak=float(x),minimum=float(f(x)))
 if f(x)>=0:return z
 def bound(s):
  a,b=x,x+s*D('.0002')
  assert f(b)>0
  for j in range(76):
   t=(a+b)/2
   if f(t)<0:a=t
   else:b=t
  return (a+b)/2
 l,r=bound(-1),bound(1)
 def rate(x):
  y,d,_=transfer(x,e,P,law)
  return abs(cmath.acos((float(y)+1j*sqrt(float(-d)))/2).imag)/(.8*float(e))
 z.update(low=float(l),high=float(r),rate=rate(x))
 L0=e*e*D('.21591825714206947')
 if L0>=r:return z
 def eig(q):
  return L0+4*K*e*e*D(str(sin(q/2)))**2+4*(1+K-K*e*e)*D(str(sin(2.5*q)))**2
 def wave(y):
  a,b=0.,.2
  for _ in range(65):
   t=(a+b)/2
   if eig(t)>y:b=t
   else:a=t
  return (a+b)/2
 q=wave(x);ql,qr=wave(l),wave(r)
 n=10*(int(2*pi/(10*(qr-ql)))+1)
 k=round(n*q/(2*pi));m=eig(2*pi*k/n)
 assert l<m<r
 z.update(q=q,p=q/(.2*float(e)),dq=qr-ql,N=n,k=k,finite=float(m),frate=rate(m))
 return z
if __name__=='__main__':
 rows=[]
 for i in range(4,10):
  for P in map(D,['.01','-.01','.1','-.1']):
   for law in ['new','old','zero']:
    z=search(D(1)/2**i,P,law);rows.append(z)
    if law=='new':print(i,P,*[format(z.get(k,0),'.6g') for k in ('peak','minimum','rate','q','p','dq','N')])
 Path('resonance.json').write_text(json.dumps(rows,indent=1))

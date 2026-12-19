import sys,os
sys.path.insert(0,'../../round316/stencil')
import stencil
from cone import *
from verify_cone import hw
def calc(n,m,l):
 u0=1-cos(.2)
 T=25.6*n*n
 ref=reference(n)
 stops=[1.]
 while stops[0]*n*n>40:stops.insert(0,stops[0]/4)
 stops.insert(0,0.)
 angles=[]
 for lo,hi in zip(stops,stops[1:]):
  for x,wx in quad(m):
   u=u0*(lo+x*(hi-lo))
   for y,wy in quad(l):
    phi=pi*y/4
    wt=wx*wy*(hi-lo)
    a,b=[mode(n,u,phi,i)for i in (1,-1)]
    angles.append((wt,detector(u,phi,20/c),a,b))
 # Interpolate a demodulated integral in reference frequency over the actual input range.
 # Averages over that frequency are equivalent to a single reference made from the two incoming waves at the center.
 def answer(deg):
  shifts=[(a[1]-ref)*T for w,d,a,b in angles]
  left,right=min(shifts),max(shifts)
  assert right-left<.1
  if right==left:return sum(w*d*(read(n,T,a,ref)+read(n,T,b,ref))for w,d,a,b in angles)
  s=0j
  xs=[left+(right-left)*j/deg for j in range(deg+1)]
  for z in xs:
   coeff=fsum(w*prod((r-u)/(z-u)for u in xs if u!=z)for (w,d,a,b),r in zip(angles,shifts))
   s+=coeff*sum(w*d*(read(n,T,a,ref+z/T)+read(n,T,b,ref+z/T))for w,d,a,b in angles)
  return s
 single=sum(w*d*(read(n,T,a,ref)+read(n,T,b,ref))for w,d,a,b in angles)
 y=answer(5)
 return single,y,abs(answer(3)/y-1)
def limit(variant):
 # Leading orientation-dependent term of the axial expansion.
 anis={'base':-1/(12*c*c),'axis':-stencil.bt*(1+kap)/(c*c),'mixed':0.,'sixth':0.}[variant]
 rows=[]
 for x,b in quad(18):
  u=x*(1-cos(.2)); z=u*(2-u)
  for y,wy in quad(12):
   phi=y*pi/4
   diff=(1-u)**4+z*z*(cos(phi)**4+sin(phi)**4)-1
   shift=-25.6*.6**3*anis*diff/2
   val=.36*(2-u)*cos(2*phi)/(.48*sqrt(2))*detector(u,phi,20/c)
   rows.append((b*wy,val,shift))
 ref=sum(w*v for w,v,t in rows)
 a=sum(w*v*hw(t)for w,v,t in rows)
 b=sum(w*v*sum(r*hw(t-s)for r,u,s in rows)for w,v,t in rows)
 return ref,a,b
if __name__=='__main__':
 variant=os.environ['STENCIL'];ref,a,b=limit(variant)
 print('limit',variant,ref,a,b,abs(a/ref-1),abs(b/ref-1))
 for n in (16,32,64,128):
  s,y,err=calc(n,24,9)
  row=next(r for r in [list(map(float,l.split())) for l in open('fine.txt')]if r[0]==n and r[1]==1 and r[2]>26)
  q=complex(*row[8:10])
  print(n,s,y,abs(s/q-1),abs(y/q-1),err)
  assert err<1e-8

from array import array
import cmath,math,sys
sys.path.insert(0,'../../round117/species')
from eig import solve,harper,put
chi=[1]+[(math.sqrt(5)-1)/4]*4
norm=sum(x*x for x in chi)
rings='--rings' in sys.argv
if not rings:
 print(0,0,1)
 print(0,0,(3+math.sqrt(5))/2,1.,0.)
for n in ((64,96) if rings else (32,64)):
 a=array('d',[0])*(2*n*n)
 for j in range(1,n):put(a,n,j-1,j,math.sqrt(j))
 ev,vec=solve(a,n,True)
 ww=[abs(v[0])**2 for v in vec]
 assert abs(sum(ww)-1)<1e-13 and abs(sum(x*x*w for x,w in zip(ev,ww))-1)<1e-13
 for s in [6,12,24,48,96]:
  rows=[]
  for a,wx in zip(ev,ww):
   for b,wy in zip(ev,ww):
    x,y=a*.025/s,b*.025/s
    if wx*wy<1e-21:continue
    tv,basis=harper(-2,y,x)
    ax=sum(math.cos(x*i) for i in range(-2,3))/5
    total=0
    if rings:rows.append((x,y,wx*wy))
    for t,v in zip(tv,basis):
     ci=sum(u.conjugate()*z for u,z in zip(v,chi))
     cy=sum(chi[j]*v[j]*cmath.exp(1j*y*j) for j in range(-2,3))
     val=ci*cy*ax/norm
     total+=val
     rows.append((t,val.real,val.imag) if rings else (x,y,t,val.real*wx*wy,val.imag*wx*wy))
    assert abs(total-ax*sum(chi[j]**2*cmath.exp(1j*y*j) for j in range(-2,3))/norm)<1e-13
  print(n,s,len(rows)//6 if rings else len(rows))
  for row in rows:print(*row)

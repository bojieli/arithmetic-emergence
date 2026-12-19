from cone import *
def verify(n,T,theta):
 # Sum both polarizations' input frequency signs in real time. Full azimuthal ring.
 H=.8/n;N=round(T/H);ref=reference(n)
 k=shell(n,0,(0.,0.,.4),1)
 u=1-cos(theta);R=20/c
 values=[0j]*3;prediction=0j;raw=0;analytic=0j
 for i in range(16):
  phi=(i+.37)*pi/8
  px=.6*sin(theta)*cos(phi);py=.6*sin(theta)*sin(phi)
  p=shell(n,0,(px,py,.6*cos(theta)),1)
  for sg in (1,-1):
   b=plus(p,k,sg)
   w=freq(n,0,b[1:]);z=-b[0]
   h=tt(skew(n,k),0)
   f=contract(h,F(n,0,p,b,2))
   force=f*H**3*w/sin(w*H)
   a=0.;v=force/2;trace=0j
   for j in range(1,N):
    trace+=2*v.real*cmath.exp(1j*ref*H*j)*(1-cos(2*pi*j/N))/N
    a,v=v,2*cos(w*H)*v-a+force*cmath.exp(-1j*z*H*j)
   raw+=abs(trace);values[0]+=trace
   values[1]+=trace*(cos((px+py)*R/sqrt(2))-cos((py-px)*R/sqrt(2)))
   values[2]+=trace*(cos(px*R)-cos(py*R))
   prediction+=read(n,T,mode(n,u,phi,sg),ref)*detector(u,phi,R)
 return abs(values[0])/raw,abs(values[1])/raw,abs(values[2]-prediction)/abs(prediction)
def hw(t):
 # Continuous Fourier transform of 1−cos(2πs) on the unit interval.
 if abs(t)<1e-14:return 1.
 return cmath.exp(.5j*t)*sin(.5*t)/(.5*t)/(1-(t/(2*pi))**2)
def asymptote(wide,widearm):
 a=b=0j
 for x,r in quad(40):
  for y,s in quad(20):
   phi=pi*y/4
   if wide:
    u=x*(1-cos(.2));m=1-u;z=u*(2-u)
    va=.36*(2-u)*cos(2*phi)/(.48*sqrt(2))
    anis=m**4+z**2*(cos(phi)**4+sin(phi)**4)-1
    shift=25.6*.6**3*anis/(24*c*c)
    vb=va*hw(shift)
    weight=detector(u,phi,20/c)
   else:
    ax=.04723062468517282
    def wave(k):
     D=.0096*x+k
     return .0144*x*cos(2*phi)/sqrt(2)/D*(1-hw(12.8*D))
    va=wave(0);vb=wave(ax)
    X=.12*sqrt(x)*20/c
    weight=(cos(X*cos(phi))-cos(X*sin(phi)))if widearm else -.5*X*X*cos(2*phi)
   a+=r*s*weight*va;b+=r*s*weight*vb
 return a,b
if __name__=='__main__':
 for n in (4,8,16):
  for T in (25.6,25.6*n*n):
   z=verify(n,T,.19/n)
   print('checks',n,T,*z)
   assert max(z)<1e-7
 def rows(file):
  return [list(map(float,z.split()))for z in open(file)]
 r=rows('fine.txt');coarse=rows('coarse.txt')
 assert len(r)==len(coarse)==36
 err=max(abs(complex(*a[i:i+2])/complex(*b[i:i+2])-1) for a,b in zip(r,coarse)for i in (8,10))
 print('quadrature',err)
 for wide,arm,i in [(False,False,-4),(False,True,-3),(True,False,-1)]:
  a,b=asymptote(wide,arm)
  e,f=[complex(*r[i][j:j+2])*(128**2 if not(wide or arm)else 1)for j in (8,10)]
  print('limit',wide,arm,a,b,abs(b/a-1),abs(e/a-1),abs(f/b-1))
  assert max(abs(e/a-1),abs(f/b-1))<.001
 for j in range(6):
  p=r[24+j];q=r[30+j];print('last',q[:8],'ratio',p[5]/q[5])

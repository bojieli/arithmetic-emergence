"""Linear charged propagation on the externally held initial scalar depression."""
from run import *
from scipy.linalg import eigh_tridiagonal
rows=[]
for k in ('ground','gauss'):
 for h in (.5,1):
  T=768;t=np.arange(0,T+.25,.5)
  P=profile(h,T,86,k)[:-1]
  r=np.arange(1,len(P)+1)*h
  for l,m in enumerate((m0,m1)):
   for kind in ('held','free'):
    pot=m*m*(1+(kind=='held')*P[:,2])**2
    A=r*P[:,l]
    w=P[0,l+4]
    c2=c*c/(h*h)
    y,V=eigh_tridiagonal(2*c2+pot,-c2*np.ones(len(r)-1))
    b=V.T@A
    den=sum(b*b*(w*w+y))
    discrete=sum(b[y<m*m]**2*(w*w+y[y<m*m]))/den
    e=np.sqrt(y)[:,None]
    j=int(24/h)
    a=V[:j]@((b[:,None])*(np.cos(t*e)+1j*(w/e)*np.sin(t*e)))
    p=V[:j]@((b[:,None])*(-e*np.sin(t*e)+1j*w*np.cos(t*e)))
    kin=abs(p)**2+pot[:j,None]*abs(a)**2
    grad=c2*np.prod(np.array([r[1:j],r[:j-1]]),axis=0)[:,None]*abs(np.diff(a/r[:j,None],axis=0))**2
    ret=(kin.sum(0)-kin[-1]/2+grad.sum(0))/den
    s=a[0]
    rows.append(dict(k=k,h=h,mode=l,kind=kind,lowest=e.min(),sub=discrete,r0=ret[0],r768=ret[-1],minret=min(ret),amp=min(abs(s/s[0])),minrate=min(2*np.angle(s[1:]/s[:-1]))))
save('well',rows)

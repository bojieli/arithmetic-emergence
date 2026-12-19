from cone import *
from scipy.integrate import quad
for n in [945,947,970,1062,1066]:
 w=Wave(n,.008)
 t=w.times
 x,B=w.best(t)
 R=np.max(abs(np.exp(-w.e*w.F(t+x))*w.W(t,x)[1]-np.exp(w.e*w.F(t-x))*w.W(t,x)[0]))
 points=np.r_[0.,np.array(w.knots)[:,:2].ravel()]
 def integral(t,q):
    return quad(lambda u:np.expm1(w.e*q*w.F(u)),0,t,points=points,epsabs=1.e-12)[0]+t
 err=max(abs(integral(s,q)-w.null(s,q))for s in np.r_[np.linspace(0,1080,31),points]for q in [1,-1])
 print(n,'max derivative product residual',R,'max quadrature difference',err,'Tmax',np.argmax(B-t),'peak μtime',max(B-t)*1e6)
 assert R<1.e-8 and err<1.e-10

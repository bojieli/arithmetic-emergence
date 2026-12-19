from helpers import *
def residual(s,o,gain):
 nodes,ww=np.polynomial.legendre.leggauss(48)
 ticks=(np.array([1.25,2,2.75])[:,None]+nodes*h).ravel()
 weights=np.tile(ww*(1-nodes**2)**4,3)
 d2=np.tile(ww*(-8*(1-nodes**2)**3+48*nodes**2*(1-nodes**2)**2)/h**2,3)
 t=2+(ticks-2)/gain
 y0=o[0];y1=1-gain*(1-o[1])
 times=t[:,None]-y0-(t[:,None]-2)*y1
 x,v=interpolate(s,times)
 R=np.zeros(7500);J=np.zeros((7500,20))
 weights*=gain**2;d2*=gain**2
 lib.residual(len(ticks),0,5,.64,*[a.ctypes.data for a in (D,b,g,x,v,weights,d2,R,J)],48)
 return R
for kind in ['mixed','wave']:
 s,o=gen(trajectory(kind,.00625,.64),0,1e-5,.003)
 print(kind,np.max(abs(residual(s,o,1)-residual(s,o,2)/4)))

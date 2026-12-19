import numpy as np
width=np.array([150.,300.,450.,600.])[:,None]
def integrate(t,r,a,h):
 f,V,K,G,H,v,g,z,zt,zr=a
 b=(t-225)/width
 x=np.clip(b+r/width,0,1)
 y=np.clip(b-r/width,0,1)
 def moment(j):
  p=j+3
  return 30*(x**p*(1/p+x*(-2/(p+1)+x/(p+2)))-y**p*(1/p+y*(-2/(p+1)+y/(p+2))))
 u=moment(0);d=moment(1);e=moment(2)
 k=h*r/2
 A=k*u;B=k*(b*u-d)*width/r;C=k*(b*b*u-2*b*d+e)*(width/r)**2
 S=A*(K-2*V)-C*G
 M=A*v*v-C*g*g
 E=A*(.5*(G+K)+V)+B*H
 return np.stack([(A*f).sum(1),E.sum(1),S.sum(1),M.sum(1),(A*zt+B*zr).sum(1),((A-C)*G+2*A*V).sum(1)],axis=1)

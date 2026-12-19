from math import *
K=.20890894205034987
eta=.41524542946407314+.04*(12*(1+K)+.2)
a,b=1+eta,1+1/eta
e=[2/a,2/b,2/b,2/a]
gamma=.001
def check(l,d,law):
 x=a-.04*l;y=b-.04*l;u=.04*l
 theta=2*asin(.5*sqrt(u*(a+b-2-u)*(x+y+x*y)))
 # phi derivatives, with gamma divided out
 dx,dy=(2*(2-x),2*(2-y)) if law=='raw' else (.08*d,.08*d)if law=='match' else(.08*l,.08*l)
 derivative=((x*y*y-x-y)*dx+(y*x*x-x-y)*dy)/(theta*sin(theta))
 def end(u,v):
  for c in [y,y,x]:u,v=v,c*v-u
  return v
 z=complex(cos(theta),-sin(theta))
 j=(z-end(1,0))/end(0,1);f=[1.,j,y*j-1,y*(y*j-1)-j,z]
 if law=='raw':weight=sum(abs(f[i+1]-f[i])**2 for i in range(4))
 else:
  weight=sum(e[i]*e[(i+1)%4]*abs(f[i+1]/e[(i+1)%4]-f[i]/e[i])**2 for i in range(4))
  if law=='match':weight-=.04*(l-d)*sum(abs(x)**2 for x in f[:4])
 response=weight/(theta*(-j.imag))
 assert abs(derivative-response)<1e-8
 return derivative,abs(derivative-response)
with open('lattice.txt','w')as out:
 print('refinement gap law source_per_gamma derivative_discrepancy D_over_L',file=out)
 for i in range(11):
  eps=2**(-i);H=1+K-K*eps**2;k=.2*eps
  for gap in [0,.21591825714206947]:
   l=eps**2*(gap+4*K*sin(k/2)**2)+4*H*sin(2.5*k)**2
   d=eps**2*(gap+4*K*(.8*sin(k/2)**2+.2*sin(2*k)**2))
   for law in ['raw','adjusted','match']:print(2**i,gap,law,*check(l,d,law),d/l,file=out)
 for phi in (-.1,.1):
  t=1+2*gamma*phi
  x,y=2+(a-2)/t,2+(b-2)/t
  print('# raw lambda=0 Phi',phi,'trace_minus_2',(x*y)**2-(x+y)**2,file=out)

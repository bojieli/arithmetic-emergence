from config import *
def derive(d,k):
 h=.2/d;K=K0/d**2;H=1+K0-K
 l=2*(K*(1-cos(k*h))+H*(1-cos(5*k*h)))
 dl=2*h*(K*sin(k*h)+5*H*sin(5*k*h))
 f=1-l/C
 # Transfer through consecutive A,B,B,A. Trace is A²B²−2AB−A²−B²+2.
 x,y=[2+.04*(fp(t)-l) for t in (0,1)]
 xk=yk=-.04*dl
 xb,yb=[.08*gamma*e*l*f*f for e in soft[:2]]
 xkb,ykb=[.08*gamma*e*dl*f*(1-3*l/C) for e in soft[:2]]
 z=.5*(x*x*y*y-2*x*y-x*x-y*y+2)
 zx=x*y*y-y-x;zy=y*x*x-x-y
 zk=zx*xk+zy*yk;zb=zx*xb+zy*yb
 zkb=zx*xkb+zy*ykb+(y*y-1)*xk*xb+(x*x-1)*yk*yb+(2*x*y-1)*(xk*yb+yk*xb)
 w=acos(z)/(4*h);s=sqrt(1-z*z)
 v=-zk/(4*h*s);wb=-zb/(4*h*s);vb=-(zkb/s+z*zk*zb/s**3)/(4*h)
 p,q=dispersion(d,k)
 assert abs(p-w/k)<1.e-9 and abs(q-v)<1.e-7
 return dict(omega=w,velocity=v,phase=-.0001*(40/v)*wb/w,group=-.0001*(40/v)*vb/v)
if __name__=='__main__':
 vals={f'{key}-{i}':derive(d,.5*i) for key,(n,d) in pairs.items() for i in (1,2)}
 Path('separation.json').write_text(json.dumps(vals,indent=1))
 for name,v in vals.items():print(name,v)

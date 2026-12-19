"""Check the moving-probe gradient reception and odd-kernel fold."""
from math import pi,cos,sin
import cmath
def test(N,shift,offset,carrier):
 E=((1,4/3),(-1,4/3),(2,-1/12),(-2,-1/12))
 pairs=[(x,w) for x in range(N) for w in range(N)]
 def grad(g,x,w):return (8*(g[x,(w+1)%N]-g[x,(w-1)%N])-(g[x,(w+2)%N]-g[x,(w-2)%N]))/12
 def inner(a,b):return (a.conjugate()*b).imag
 g={(x,w):cos(2*pi*x/N)*cmath.exp(2j*pi*w/N)+.13j*sin(6*pi*w/N) for x,w in pairs}
 h={(x,w):sin(4*pi*x/N)*(cmath.exp(-4j*pi*w/N)+.54) for x,w in pairs}
 background={(x,w):.3*cos(2*pi*x/N)+.7*cos(4*pi*x/N)*sin(2*pi*w/N) for x,w in pairs}
 c={(x,w):background[(x+shift)%N,(w+offset)%N] for x,w in pairs}
 cg={i:g[i]*c[i] for i in pairs}
 direct=0.;density={}
 for x,w in pairs:
  i=x,w
  terms=[(((x+d)%N,w),a) for d,a in E]+[((x,(w+d)%N),a) for d,a in E]
  force=sum(a*(c[i]+c[j])*(g[i]-g[j]) for j,a in terms)
  force+=2*carrier**2*cg[i]-2j*carrier*(c[i]*grad(g,x,w)+grad(cg,x,w))
  direct+=inner(force,h[i])
  density[i]=sum(a*inner(g[i]-g[j],h[i]-h[j]) for j,a in terms)+2*carrier**2*inner(g[i],h[i])+2*carrier*(grad(g,x,w).conjugate()*h[i]-g[i].conjugate()*grad(h,x,w)).real
 full=sum(c[i]*density[i] for i in pairs)
 def odd(a,w):
  x=a%N
  return (-density[N-x,w] if x>N//2 else density[x,w])
 folded=sum(background[x,w]*(odd(x-shift,(w-offset)%N)+odd(-x-shift,(w-offset)%N))*(.5 if x in (0,N//2) else 1.) for x in range(N//2+1) for w in range(N))
 return max(abs(direct-full),abs(direct-folded))/max(1.,abs(direct))
if __name__=='__main__':
 err=max(test(n,s,o,p) for n in (14,32) for s,o in ((1,-3),(3,2)) for p in (-.44,.88))
 print('Moving adjoint discrepancy',err)
 assert err<1e-11

from math import pi,sin,cos
import cmath
W=1.20890894205034952
def test(n,ky,kw,shift):
 points=[(x,y,w) for x in range(n) for y in range(n) for w in range(n)]
 E=[(1,4/3),(-1,4/3),(2,-1/12),(-2,-1/12)]
 def move(i,k,h):
  p=list(i);p[k]=(p[k]+h)%n;return tuple(p)
 def grad(g,i,k):
  return (8*(g[move(i,k,1)]-g[move(i,k,-1)])-(g[move(i,k,2)]-g[move(i,k,-2)]))/12
 def adv(g,i):return ky*grad(g,i,1)+kw*grad(g,i,2)
 def dot(a,b):return (a.conjugate()*b).imag
 g={(x,y,w):cos(2*pi*x/n)*cmath.exp(2j*pi*(w+2*y)/n)+.13j*sin(6*pi*w/n) for x,y,w in points}
 h={(x,y,w):sin(4*pi*x/n)*(cmath.exp(2j*pi*(2*w+3*y)/n)+.54) for x,y,w in points}
 b={(x,y,w):.7*cos(2*pi*x/n)*sin(2*pi*(w+y)/n)+.15*cos(4*pi*(w-y)/n) for x,y,w in points}
 c={i:b[tuple((j+d)%n for j,d in zip(i,shift))] for i in points}
 cg={i:g[i]*c[i] for i in points};direct=0.;density={}
 for i in points:
  terms=[(move(i,k,r),a) for r,a in E for k in range(3)]
  force=sum(a*(c[i]+c[j])*(g[i]-g[j]) for j,a in terms)
  force+=2*(ky*ky+kw*kw)*cg[i]-2j*(c[i]*adv(g,i)+adv(cg,i))
  direct+=W*dot(force,h[i])
  density[i]=W*(sum(a*dot(g[i]-g[j],h[i]-h[j]) for j,a in terms)+2*(ky*ky+kw*kw)*dot(g[i],h[i])+2*(adv(g,i).conjugate()*h[i]-g[i].conjugate()*adv(h,i)).real)
 full=sum(c[i]*density[i] for i in points)
 def odd(x,y,w):
  a=(x-shift[0])%n
  return (-1 if a>n//2 else 1)*density[min(n-a,a),(y-shift[1])%n,(w-shift[2])%n]
 folded=sum(b[x,y,w]*(odd(x,y,w)+odd(-x,y,w))*(.5 if x in (0,n//2) else 1.) for x,y,w in points if x<=n//2)
 return direct,max(abs(direct-full),abs(direct-folded))/max(1.,abs(direct))
if __name__=='__main__':
 a=[test(n,ky,kw,s) for n in (8,12) for ky,kw in ((-.8,1.5),(.8,1.5),(.8,-1.5)) for s in ((1,-2,3),(-2,1,1))]
 print('largest residual',max(x[1] for x in a),'largest direct signal',max(abs(x[0]) for x in a))
 assert max(x[1] for x in a)<1e-10 and max(abs(x[0]) for x in a)>1

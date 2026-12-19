from run import *
fits=json.loads(Path('results.json').read_text())
def factor(n,l):
 z=fits[n]
 if 'a' in z:return (1-z['a']*l/C)*z['scale']
 return evalpoly(z['coeff'],l)**2
A,B=float(ref.A),float(ref.B)
def omega(l):
 a,b=2+(f-l)/25,2+(g-l)/25
 return acos(1+((a*b)**2-(a+b)**2)/2)/.8
def mode(n,l,phi):
 weights=[factor(n,x)*x for x in (l,C-l)]
 def step(i):
  u,p,v,w=[int(i==j) for j in range(4)]
  for t,q in zip([A,B,-B,-A],[G,2-G,2-G,G]):
   y=phi*q
   a,b=[-.8+.2*log(abs(t+k*y)) for k in [1,-1]]
   a,b=(a+b)/2,(a-b)/2
   gain=.002*y/hypot(1,y)
   u,p,v,w=(2+.04*(a-l+gain*weights[0]))*u-p+.04*b*v,u,(2+.04*(a-C+l+gain*weights[1]))*v-w+.04*b*u,v
  return u,p,-v,-w
 m=[step(j) for j in range(4)]
 tr=sum(m[j][j] for j in range(4))
 tr2=sum(m[i][j]*m[j][i] for i in range(4) for j in range(4))
 y=.5*tr;z=sqrt(.5*(tr2+4)-y*y)
 c=min([(y+z)/2,(y-z)/2],key=lambda x:abs(x-cos(.8*omega(l))))
 return acos(c)/.8
def source(n,l):
 # Positive-action normalization computed by propagating a complex carrier for a period.
 z=complex(cos(.8*omega(l)),-sin(.8*omega(l)))
 def period(u,p):
  for t in (A,B,-B,-A):u,p=(2+.04*(-.8+.2*log(abs(t))-l))*u-p,u
  return u
 u=1;prev=(z-period(1,0))/period(0,1)
 J=prev.imag/.2
 S=0
 for t,q in zip([A,B,-B,-A],[G,2-G,2-G,G]):
  S+=q*l*factor(n,l)*abs(u)**2/4
  u,prev=(2+.04*(-.8+.2*log(abs(t))-l))*u-prev,u
 return S/(J*omega(l))
def evaluate(n,l):
 raw=[-(mode(n,l,p)-mode(n,l,-p))/(.002*p*omega(l)) for p in (.01,.005)]
 z=R(l)*factor(n,l)
 return [l,z,source(n,l)-z,*[x-z for x in raw],(4*raw[1]-raw[0])/3-z]
def ray(n,l0,v,branch):
 def eig(p):return l0+4*K*sin(.1*p)**2+4*sin(.5*p)**2
 def w(p):return omega(eig(p))
 def grad(p):return -w(p)*R(eig(p))*factor(n,eig(p))
 def d(fun,x,h=.0002):return (fun(x-2*h)-8*fun(x-h)+8*fun(x+h)-fun(x+2*h))/(12*h)
 lo,hi=(0,1.) if branch=='L' else (1.,3.25)
 for _ in range(42):
  p=(lo+hi)/2
  if (d(w,p)<v)==(branch=='L'):lo=p
  else:hi=p
 if v==0 and branch=='L':p=0.
 assert abs(d(w,p)-v)<1e-6
 h=.002
 curv=(16*(w(p-h)+w(p+h))-w(p-2*h)-w(p+2*h)-30*w(p))/(12*h*h)
 acc=-curv*grad(p)+v*d(grad,p)
 return [l0,v,branch,p,acc,1-2*v*v,-grad(p)*(1-v*v)/(w(p)-v*p)]
if __name__=='__main__':
 bands=[float(ref.band(r)[0]) for r in (1,2)]
 out={}
 for n in fits:
  rows=[evaluate(n,level) for l in bands for q in [0,.04,.08,.16,.25,.4,pi/5] for x in [l+4*K*sin(q/2)**2+4*sin(2.5*q)**2] for level in [x,C-x]]
  rays=[ray(n,b,v,branch) for b in bands for v in [0,.125,.25,.5,.68] for branch in 'LH']
  errors=[max(abs(t[j]) for t in rows) for j in range(2,6)]
  print(n,*[format(x,'.3g') for x in errors],*[round(t[4],5) for t in rays if t[1]==.68])
  out[n]=dict(values=rows,rays=rays,errors=errors)
 Path('checks.json').write_text(json.dumps(out,indent=1))

import sys,json
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,'../../round117/limit')
from run import K,G,D0,R0,gamma,M,a0,b0,mode
from math import tau,sqrt,sin,asin
def evaluate(i,j,k):
 e=2**(-i);m=M[j];a=tau*k/5
 c=sqrt(D0*(1+K-.96*K*e**2));H=1+K-K*e**2
 def state(p):
  x=.2*e*p
  L=e**2*(m+4*K*sin((x+a)/2)**2)
  L4=e**2*(m+4*K*sin(2*(x+a))**2)
  l=L+4*H*sin(2.5*x)**2
  w,r,z=mode(l);v=.2*r*(2*K*e*e*sin(x+a)+10*H*sin(5*x))
  return w/e,v,l,(l,L,.8*L+.2*L4),[-gamma*z*(w/e)*(q/l) for q in (l,L,.8*L+.2*L4)]
 lo,hi=-.4/e,.4/e
 for _ in range(60):
  mid=(lo+hi)/2
  if state(mid)[1]>0:hi=mid
  else:lo=mid
 p0=(lo+hi)/2;w0,_,_,_,B0=state(p0)
 def bias(l,t,u):
  x=a0-.04*(l-2*gamma*t*u*G)
  y=b0-.04*(l-2*gamma*t*u*(2-G))
  # Stable evaluation of a+b−ab via a0+b0=a0 b0.
  A=.04*(l-2*gamma*t*u*G);B=.04*(l-2*gamma*t*u*(2-G))
  d=A*(b0-1)+B*(a0-1)-A*B
  return 2*asin(sqrt(d*(x+y+x*y))/2)/(.8*e)
 out=[]
 for direction in [1,-1]:
  def f(y):return direction*state(p0+direction*y)[1]/c
  a1,b1=0,3.5/e
  for _ in range(65):
   u=(2*a1+b1)/3;v=(a1+2*b1)/3
   if f(u)<f(v):a1=u
   else:b1=v
  peak=(a1+b1)/2
  for t in ([0,.5,.68,.9] if direction==1 else [.5,.68,.9]):
   row=dict(i=i,j=j,k=k,beta=direction*t,maximum=f(peak),p0=p0)
   if t>f(peak):out.append(row);continue
   l1,h1=0,peak
   for _ in range(58):
    x=(l1+h1)/2
    if f(x)<t:l1=x
    else:h1=x
   p=p0+direction*(l1+h1)/2
   w,v,l,probes,B=state(p)
   assert abs(v/c-direction*t)<1e-9
   q=w-v*(p-p0);s=sqrt(1-t*t)
   row.update(p=p,H=w,w0=w0,q=q)
   for n,rule in enumerate(['full','unit','blend']):
    def acc(step):
     def reduced(x):
      a=state(x)
      return v*a[4][n]-B[n]*a[1]
     return (reduced(p-2*step)-8*reduced(p-step)+8*reduced(p+step)-reduced(p+2*step))/(12*step*gamma*R0*c*c)
    ac=acc(.00025)
    charge=B[n]/B0[n]
    shift=B[n]/B0[n]*w0/q
    up=bias(l,probes[n],.001);down=bias(l,probes[n],-.001)
    row[rule]=dict(charge=charge,shift=shift,acc=ac,
     rest=-B0[n]/(gamma*R0*w0),scalar_error=max(abs(charge/s-1),abs(shift-1),abs(ac-s*s)),
     full_error=max(abs(charge*s-1),abs(shift*s*s-1),abs(ac-1+2*t*t)),
     derivative_error=abs(ac-acc(.0005)),bias_error=abs((up-down)/.002/B[n]-1))
   out.append(row)
 return out
rows=[r for i in range(1,9) for j in range(2) for k in range(-2,3) for r in evaluate(i,j,k)]
Path('results.json').write_text(json.dumps(rows,indent=1))
with open('summary.txt','w') as out:
 print('i count rule max_rest_err charge_rel_err comoving_fraction_err acc_abs_err combined_scalar_E combined_Ek0 combined_full_E accel_difference weak_response_difference',file=out)
 for i in range(1,9):
  cases=[r for r in rows if r['i']==i and 'H' in r]
  for rule in ('full','unit','blend'):
   def mx(f,sel=cases):return max(abs(f(r[rule],sqrt(1-r['beta']**2))) for r in sel)
   vals=[mx(lambda x,s:x['rest']-1),mx(lambda x,s:x['charge']/s-1),mx(lambda x,s:x['shift']-1),mx(lambda x,s:x['acc']-s*s),mx(lambda x,s:x['scalar_error']),mx(lambda x,s:x['scalar_error'],[r for r in cases if r['k']==0]),mx(lambda x,s:x['full_error']),mx(lambda x,s:x['derivative_error']),mx(lambda x,s:x['bias_error'])]
   print(i,len(cases),rule,*['%.8g'%x for x in vals],file=out)

from pathlib import Path
import json,random,math
from itertools import product
def audit():
 h=.2;k=.20890894205034952;rng=random.Random(568)
 m=10;n=20
 I=list(product(range(m),range(m),range(n),range(5)))
 def neighbor(i,a,d):
  x=list(i);x[a]=(x[a]+d)%[m,m,n][a]
  if a==1:x[3]=(x[3]+x[0]*d)%5
  return tuple(x)
 def state():
  return {i:(-1)**sum(i[:3])*84.8+rng.uniform(-70,70) for i in I}
 u,p=state(),state()
 f={i:x*(.1*math.log(x*x)-1) for i,x in u.items()}
 v={i:2*u[i]-p[i]+h*h*(f[i]+sum((k if abs(d)==1 else 1)*(u[neighbor(i,a,d)]-u[i]) for a in range(3) for d in (-1,1,-5,5))) for i in I}
 out=[]
 for j in [1,5]:
  def D(x,i):return (x[neighbor(i,2,j)]-x[neighbor(i,2,-j)])/(2*j)
  def P(x,y):return math.fsum(x[i]*D(y,i)/h for i in I)
  delta=P(v,u)-P(u,p)
  source=math.fsum(f[i]*D(u,i)*h for i in I)
  err=abs(delta-source)/math.fsum(abs(u[i]*D(p,i)/h) for i in I)
  assert err<1e-12
  out.append(dict(j=j,delta=delta,source=source,error=err))
 return out
def read(i):
 A=[list(map(float,l.split())) for l in Path(f'packet{i}.txt').read_text().splitlines()]
 assert len(A)==905 and all(len(x)==14 and x[1]==t*8 and all(map(math.isfinite,x)) for t,x in enumerate(A))
 def points(j):
  out=[]
  for x in A:
   k=3 if j==1 else 7
   P,N,H,C=x[k:k+4]
   q=j*C/x[12]
   assert abs(q)<=1
   out.append(dict(time=x[1]*.2,total=P,neutral=N,first=H,second=P-H-N,core=C,exterior=H-C,other=P-H,J=x[11],Jcore=x[12],q=math.asin(q)/j))
  return out
 def summary(j):
  B=points(j)
  x,y=B[0],B[-1]
  loss=x['core']-y['core']
  exterior=y['exterior']-x['exterior']
  fields=y['other']-x['other']
  drift=x['total']-y['total']
  assert abs(loss-exterior-fields-drift)<1e-10*abs(x['total'])
  shares=dict(exterior=exterior/loss,other_harmonics=fields/loss,nonlinear=drift/loss)
  return dict(j=j,samples=B[::226],shares=shares,loss=loss,significant=loss>.05*x['J']*math.sin(j*.16)/j,drift=drift/x['total'],
    max_drift=max(abs(z['total']/x['total']-1) for z in B),gradient_error=abs(x['q']-.16))
 p=[summary(j) for j in [1,5]]
 out=dict(estimates=p,dominant=[k for k in p[0]['shares'] if all(q['significant'] and q['shares'][k]>.5 for q in p)],
   final_disagreement=abs(p[0]['samples'][-1]['q']-p[1]['samples'][-1]['q']))
 if i<2:
  Z=[list(map(float,l.split())) for l in Path(f'../../round96/core/reference{1-i}.txt').read_text().splitlines()]
  out['agreement']=dict(center=max(abs(math.remainder(x[2]-y[3],200)) for x,y in zip(A,Z)),J=max(abs(x[11]/(2.5*y[24])-1) for x,y in zip(A,Z)),core=max(abs(x[12]/(2.5*y[25])-1) for x,y in zip(A,Z)))
 return out
if __name__=='__main__':
 out=dict(audit=audit(),experiments={i:read(i) for i in range(3) if Path(f'packet{i}.txt').exists()})
 if 0 in out['experiments']:out['calibrated']=all(z['max_drift']<.001 and z['gradient_error']<.001 for z in out['experiments'][0]['estimates'])
 Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
 print(out['audit'],out.get('calibrated'))
 for i,y in out['experiments'].items():print(i,y.get('agreement'),y['dominant'],y['final_disagreement'],[(x['shares'],x['samples'][-1]['q']) for x in y['estimates']])

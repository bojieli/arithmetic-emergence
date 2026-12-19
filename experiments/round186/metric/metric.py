from decimal import Decimal as D,getcontext
from pathlib import Path
import json,math
getcontext().prec=76
h=D('.2')
k0=D('.20890894205034952')
g=D('.032')
C=12*(1+k0)
f0=D('-.8')+h*D('84.79318771573914').ln()
eta=1+h*h*f0
e=[D(1),eta,eta,D(1)]
f1=(1/eta-1)/h**2
def mass(r):
 if not r:return D(0)
 a=[D(1)]*5
 def diag(j):
  x=(j*r)%5
  return 6 if not x else 4+(((D(5).sqrt() if x in (1,4) else -D(5).sqrt())-1)/2)
 for i in range(800):
  b=[a[j-1]+a[(j+1)%5]+diag(j)*a[j] for j in range(5)]
  a=[v/b[0] for v in b]
 return k0*(8-b[0])
m=[mass(r) for r in range(3)]
def theta2(trace):
 z=2-trace
 # acos(1-z/2)^2=2 sum_j z^j / (j^2 binomial(2j,j))
 u=z;s=u
 for j in range(1,100):
  u*=z*j*j/(2*(j+1)*(2*j+1))
  s+=u
  if abs(u)<D('1e-72'):break
 return s
def axis(x):
 # 2(1-cos(sqrt(x))) via series, also valid near 0 from below
 s=x;v=x
 for j in range(2,14):
  v*=-x/(2*j*(2*j-1))
  s+=v
 return s
def y(r,eps,phi,p2):
 x=(h*eps)**2*p2
 k=k0*eps**2
 H=1+k0-k
 l=m[r]*eps**2+k*axis(x)+H*axis(25*x)
 d=m[r]*eps**2+k*(D('.8')*axis(x)+D('.2')*axis(16*x))
 if r==0:d*=(1-l/C)**2
 a,b,c,t=D(1),D(0),D(0),D(1)
 for f,v in zip([f0,f1,f1,f0],e):
  u=v*phi
  j=2+h*h*(f-l+2*g*u*d/(1+u*u).sqrt())
  a,b,c,t=j*a-c,j*b-t,a,b
 return theta2(a+t)/(4*h*eps)**2
def record(r,eps,step):
 def kinetic(phi):return (y(r,eps,phi,step)-y(r,eps,phi,-step))/(2*step)
 K=kinetic(0)
 G=-(kinetic(step)-kinetic(-step))/(4*step*g*K)
 row=dict(speed=K.sqrt(),G=G)
 if r:
  rest=y(r,eps,0,0)
  A=-(y(r,eps,step,0)-y(r,eps,-step,0))/(4*step*g*rest)
  row.update(free=rest.sqrt(),A=A)
 return row
def run():
 ref=json.loads(Path('reference.json').read_text())
 pref=sum(a**3 for a in e)/sum(a**2 for a in e)
 rows=[]
 for k in range(11):
  eps=1/D(2)**k
  q=[record(i,eps,D('1e-14')) for i in range(3)]
  alt=[record(i,eps,D('1e-11')) for i in range(3)]
  err=max(abs(q[i][key]-alt[i][key]) for i in range(3) for key in q[i])
  a,b=q[1:]
  shift={}
  for phi in ['-.1','-.01','.01','.1']:
   p=D(phi)
   shift[phi]=(y(1,eps,p,0)/y(2,eps,p,0)).sqrt()*b['free']/a['free']-1
  G0=q[0]['G']
  expect=pref*4*k0*eps**2/(25*(1+k0)-24*k0*eps**2)
  werr=max(abs(float(q[i]['free'])/ref[str(i)]['records'][k]['lower_frequency']-1) for i in (1,2))
  row=dict(eps=eps,neutral=q[0],one=a,two=b,deltaA=a['A']-b['A'],deltaG1=a['G']-G0,deltaG2=b['G']-G0,
      neutral_fraction=G0/a['A'],ratios=shift,max_step_change=err,analytic_error=G0-expect,free_ref_error=werr)
  rows.append(row)
  print(k,*(f'{float(v):.10g}' for v in (a['A'],b['A'],G0,a['G'],b['G'],row['deltaA'],shift['.1'],werr)))
 def extract(r):return {k:r[k] for k in ['deltaA','deltaG1','deltaG2']}|dict(G0=r['neutral']['G'],finite=r['ratios']['.1'])
 u,v=map(extract,rows[-2:])
 out=dict(records=rows,order={k:math.log2(abs(u[k]/v[k])) for k in u},
   temporal=pref,critical_correction=f1-(D('-.8')+h*D('35.209983648649875').ln()))
 Path('results.json').write_text(json.dumps(out,default=float,indent=1))
 print(out['order'],pref,out['critical_correction'])
if __name__=='__main__':run()

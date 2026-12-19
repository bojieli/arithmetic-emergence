import sys,json,math,cmath
from pathlib import Path
from decimal import Decimal as D
sys.dont_write_bytecode=True
sys.path.insert(0,'../../round118/field')
from test import C,K,eta,A,B,fp,r,dt,gamma
a,b=1+eta,1+1/eta
g=[2/a,2/b,2/b,2/a]
z=[a,b,b,a]
def trace(x,y):
 return (x*y)**2-(x+y)**2+2
def t(l):
 return trace(a-dt*l,b-dt*l)
def bisect(f,l,h):
 assert f(l)<=0 and f(h)>=0
 for _ in range(130):
  m=(l+h)/2
  if f(m)<0:l=m
  else:h=m
 return (l+h)/2
edge=bisect(lambda l:-2-t(l),C,D('14.59'))
def sat(x):return x/(1+x*x).sqrt()
assert abs(t(0)-2)<D('1e-46')
assert abs(2+dt*fp(A)-a)<D('1e-46') and abs(2+dt*fp(B)-b)<D('1e-46')
assert abs(A-3*B-dt*((fp(B)-D('.2'))-C)*B)<D('1e-44')
out=dict(C=float(C),K=float(K),edge=float(edge),margin=float(edge-C*(1+2*gamma)),critical_residual=float(t(0)-2))
def t_bias(l,p):
 return trace(*[z[i]-dt*l*(1-2*gamma*sat(g[i]*p)) for i in range(2)])
rows=[]
for v in json.loads(Path('../../round118/field/resonance.json').read_text()):
 if v['law']!='new':continue
 p,l=D(str(v['phi'])),D(str(v['peak']))
 x,y=t_bias(l,p),t_bias(C-l,p)
 assert max(abs(x),abs(y))<2
 rows.append(dict(e=v['e'],phi=v['phi'],accessible='q' in v,peak=v['peak'],old_disc=v['minimum'],disc=float((x+y)**2/4),x=float(x),y=float(y)))
out['homogeneous']=rows
print({k:v for k,v in out.items() if k!='homogeneous'},len(rows))
def pump(P,m,p):
 return [sat(p*D(str(math.cos(math.tau*((m*n)%P)/P)))) for n in range(P)]
def uniform(l,P,m,p):
 X,Y,W,Z=map(D,(1,0,0,1))
 for i,u in enumerate(pump(P,m,p)):
  c=z[i%4]-dt*l*(1-2*gamma*u)
  X,Y,W,Z=c*X-W,c*Y-Z,X,Y
 assert abs(X*Z-Y*W-1)<D('1e-36')
 tr=abs(X+Z)
 return dict(trace_excess=float(tr-2),growth=math.acosh(float(tr/2))/P if tr>2 else 0)
rows=[]
P=900
for m in (1,P//4-1):
 target=D(str(2*math.cos(4*math.pi*m/P)))
 l=bisect(lambda l:target-t(l),D(0),C)
 print(m,l)
 for p in map(D,['0','.01','-.01','.1','-.1']):
  for j in [m,m+1]:
   row=dict(l=float(l),P=P,resonance=m,drive=j,phi=float(p),**uniform(l,P,j,p))
   rows.append(row)
   print(row['phi'],j,row['growth'])
out['uniform']=rows
def omega(l):return math.acos(float(t(l)/2))/4
def total(l):return omega(l)+omega(l+C/3)
def select(P):
 old=D('.00030571')
 m=round(P*total(old)/math.tau)
 l=bisect(lambda l:total(l)-math.tau*m/P,D('.00020'),D('.00042'))
 return abs(float(l-old)),abs(math.sin(P*omega(l))),P,m,l
_,_,P,m,l=min(i for i in map(select,range(8800,9201,4)) if i[1]>.75)
print(P,m,l)
def alt(l,P,m,p):
 M=[[D(i==j) for i in range(4)] for j in range(4)]
 for i,u in enumerate(pump(P,m,p)):
  x=z[i%4]-dt*l
  y=x-dt*C/3
  c=2*gamma*u*l*dt
  M=[[x*v-w+c*r,v,y*r-s+c*v,r] for v,w,r,s in M]
 tr=sum(M[i][i] for i in range(4))
 tr2=sum(M[i][j]*M[j][i] for i in range(4) for j in range(4))
 disc=tr2/2+2-(tr/2)**2
 phase=[cmath.acos((float(tr/2)+s*cmath.sqrt(float(disc)))/2) for s in (-1,1)]
 return dict(disc=float(disc),growth=max(abs(k.imag) for k in phase)/P)
eps=math.sqrt(float(l)/.21591825714206947)
rows=[]
for p in map(D,['0','.1','-.1','.01','-.01']):
 for j in [m,m+1,0]:
  row=dict(P=P,l=float(l),eps=eps,resonance=m,drive=j,phi=float(p),**alt(l,P,j,p))
  print(row['phi'],j,row['growth'],row['disc'])
  rows.append(row)
out['alternating']=rows
Path('results.json').write_text(json.dumps(out,indent=1)+'\n')

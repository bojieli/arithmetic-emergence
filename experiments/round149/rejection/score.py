from pathlib import Path
import math,json,cmath,sys
delta=math.tau/5
pred=[list(map(float,x.split()))for x in Path('forecast.txt').read_text().splitlines()]
T=pred[1][1]
ratio=(complex(*pred[1][2:4])/complex(*pred[0][2:4])).conjugate()
H=[1]
for _ in range(18):
 z=[0.]*(len(H)+4)
 for i,a in enumerate(H):
  for j in range(5):z[i+j]+=a*.2
 H=z
wave=[cmath.exp(1j*delta*(j%5))for j in range(-36,37)]
def project(u):
 q=[a*b*c.conjugate()for a,b,c in zip(H,u,wave)]
 return complex(math.fsum(t.real for t in q),math.fsum(t.imag for t in q))
def intensity(u):return [abs(x)**2 for x in u]
def energy(u):return math.fsum(x*y for x,y in zip(H,intensity(u)))
def field(x):return [complex(*x[i:i+2])for i in range(1,len(x),2)]
def phase(z):return cmath.phase(z*z)/delta
def classify(v,tot,cut):
 return 3*round(phase(v))%5 if abs(v)>cut*tot else 5
def scores(r,cut):
 X,Y=map(field,r)
 E=energy(Y)
 est=project(X)
 mix=project(intensity(X))
 raw=project(intensity(Y))
 hat=[y-T*est*v for y,v in zip(Y,wave)]
 V=project(intensity(hat))
 W=raw-T*ratio*mix
 def f(v,e):
  return [classify(v,e,cut),abs(v)/e,phase(v),v.real/e,v.imag/e]
 return dict(raw=f(raw,E),field=f(V,energy(hat)),intensity=f(W,E),estimate=[est.real,est.imag],E=E)
res=[]
for line in Path('local.jsonl').read_text().splitlines():
 j,r=json.loads(line)
 a,b,g,k,p=j
 cut=1e-12*(1024 if g==.032 else 1)
 w=a*b%5 if a>=0 and b>=0 and g else 5
 z=scores(r,cut)
 amp=8e-11/math.sqrt((1+4*((math.sqrt(5.)-1)/4)**2)/10)
 er=abs(complex(*z['estimate'])-amp*cmath.exp(1j*p))if k==4 else abs(complex(*z['estimate']))
 print(a,b,g,k,round(p,3),w,*['%d/%.3g/%.3f'%tuple(z[s][:3])for s in ('raw','field','intensity')],'%.3g'%er)
 res.append(dict(job=j,want=w,cut=cut,est_err=er,**z))
if len(sys.argv)==1:assert len(res)==33
Path('scores.json').write_text(json.dumps(res,indent=1))

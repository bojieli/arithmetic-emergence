from pathlib import Path
import json,math,cmath
def load(file):
 out={}
 for l in Path(file).read_text().splitlines():
  m,p,a,b,t,x,y,d=l.split()
  out[int(m),int(p),int(a),int(b),int(t)]=complex(float(x),float(y))
 assert len(out)==11520
 return out
ref=load('../stripe/samples.txt')
trial=load('samples.txt')
def ok(z,a,b):
 return abs(z)>1e-24 and 3*round(cmath.phase(z)*5/math.tau)%5==a*b%5
out=[]
for m in range(16):
 for p in [0,1]:
  base=(m&4)+2*(m&1)+(m&2)//2
  pairs=[(z,ref[base,p,a,b,t],a,b) for (mode,paired,a,b,t),z in trial.items() if m==mode and p==paired and a>0 and b>0]
  assert len(pairs)==192
  r=dict(m=m,p=p,reference=base,error=max(abs(z-w) for z,w,a,b in pairs),correct=sum(ok(z,a,b) for z,w,a,b in pairs),target=sum(ok(w,a,b) for z,w,a,b in pairs),changed=sum(ok(z,a,b)!=ok(w,a,b) for z,w,a,b in pairs))
  out.append(r)
  if not p:print(m,r['correct'],r['target'],r['changed'],r['error'])
Path('results.json').write_text(json.dumps(out,indent=1))

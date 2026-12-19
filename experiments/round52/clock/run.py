import math,json,hashlib
from pathlib import Path
def load(path,step=.4):
 data={}
 for row in Path(path).read_text().splitlines():
  v=list(map(float,row.split()))
  assert len(v)==20 and all(map(math.isfinite,v))
  r=data.setdefault(tuple(v[:7]),[])
  assert abs(v[7]-step*len(r))<1e-6
  r.append(v[8:])
 return data
def unwrap(x,m):
 return [math.remainder(b-a,m) for a,b in zip(x,x[1:])]
def rate(dx):
 n=len(dx)
 return 6*sum((i+1)*(n-i)*x for i,x in enumerate(dx))/(n*(n+1)*(n+2)*.4)
def evaluate(r,q,cfg,t):
 m,S,d,L,T,v,e=cfg
 c=math.sqrt(1+.01/S**2) if S else 1
 n=1+round(t/.4)
 assert len(q)>=n and len(r)>=n
 z=r[:n]+q[:n]
 def phase(y,j):return unwrap([x[j] for x in y[:n]],math.tau)
 maxstep=max(abs(x) for y in [r,q] for j in [4,5] for x in phase(y,j))
 R,M=([rate(phase(y,j)) for j in [4,5]] for y in [r,q])
 C,D=[a/b for a,b in zip(M,R)]
 dv=[x/.4 for x in unwrap([x[0] for x in q[:n]],L)]
 P=sum(math.sqrt(1-(v/c)**2) for v in dv)/len(dv)
 speed=sum(dv)/len(dv)
 def hit(fun):return next((round(.4*i,2) for i in range(n) if fun(r[i]) or fun(q[i])),None)
 loss=hit(lambda x:x[3]<.5)
 fade=hit(lambda x:x[7]<.2)
 gap=hit(lambda x:abs(x[1])>2)
 ok=all(x is None for x in (loss,fade,gap)) and min(x[2] for x in z)>.5 and abs(speed-v)<.02 and maxstep<math.pi*.9
 return dict(cfg=cfg,t=t,rest=R,moving=M,speed=speed,P=P,carrier=C,tag=D,diff=D/C-1,carrier_err=C/P-1,tag_err=D/P-1,loss=loss,fade=fade,gap=gap,valid=ok,passes=ok and max(abs(D/C-1),abs(C/P-1),abs(D/P-1))<.001,maxstep=maxstep,min_carrier_core=min(x[2] for x in z),min_tag_core=min(x[3] for x in z),min_tag_amp=min(x[7] for x in z),max_gap=max(abs(x[1]) for x in z),max_gain=max(x[9]/y[0][9] for y in (r,q) for x in y[:n]))
def analyze(path):
 data=load(path)
 out=[]
 for cfg,q in data.items():
  m,S,d,L,T,v,e=cfg
  if not v:continue
  for t in sorted(set([120,240,int(T)])):
   y=evaluate(data[(m,S,d,L,T,0,e)],q,cfg,t)
   out.append(y)
   if t==T:print('X' if m==5 else 'W',int(S),int(d),v,e,*['%.5g'%y[x] for x in ['speed','carrier_err','tag_err','diff','min_tag_core','min_tag_amp','max_gap']],y['valid'],y['passes'])
 return out
if __name__=='__main__':
 assert hashlib.sha256(Path('plan.md').read_bytes()).hexdigest()==Path('plan.sha256').read_text().split()[0]
 d={p:analyze(p+'.txt') for p in ['standard','follow','boost4096','boost8192']}
 Path('results.json').write_text(json.dumps(d,indent=2)+'\n')

from array import array
from pathlib import Path
import math,cmath,json,sys,hashlib,statistics
signs=(1,-1,0)
ranges={'center':(0,8),'interior':(30,40),'outside':(67,75)}
thresholds=(1e-12,2e-10,1e-9)
pairs=[(a,b) for a in range(-1,5) for b in range(-1,5)]
def raw(path,n):
 v=array('d')
 with Path(path).open('rb') as f:
  v.fromfile(f,n)
  assert not f.read()
 if sys.byteorder!='little':v.byteswap()
 assert all(map(math.isfinite,v))
 return v
def data(profile,sign):
 return raw(f'{profile}.{sign}.bin',36*32*76*3)
def idx(a,b,t,w):return ((((a+1)*6+b+1)*32+t-1)*76+w)*3
def check():
 errs={}
 for sign in [1,-1]:
  d=data(0,sign);r=raw(Path('../../round75/transfer')/f'{sign}.bin',36*256*61*3)
  mx=0;n=0
  for a,b in pairs:
   for t in range(1,33):
    i=idx(a,b,t,30);j=(((a+1)*6+b+1)*256+t-1)*61*3
    mx=max(mx,max(abs(d[i+k]-r[j+k]) for k in range(46*3)));n+=46*3
  print('R75 replication',sign,n,mx);assert mx<1e-7
  errs[sign]=dict(n=n,maximum=mx)
 return errs
if __name__=='__main__':
 errors=check()
 if '--check' in sys.argv:sys.exit()
def cone(d,ref,profile):
 checks={k:[0,0.] for k in ('core','unreached','before_A')}
 def check(name,i,j,q):
  row=checks[name];row[0]+=3
  row[1]=max(row[1],max(abs(d[i+k]-q[j+k]) for k in range(3)))
 R=60 if profile==1 else 50
 for a,b in pairs:
  for t in range(1,33):
   for w in range(76):
    i=idx(a,b,t,w)
    if math.sqrt(w*w+25**2+9**2)+5*t<=R:check('core',i,i,ref)
    if w>60+5*t:check('unreached',i,idx(-1,-1,t,w),d)
    if w>60+5*max(0,t-2) or t<=2:check('before_A',i,idx(-1,b,t,w),d)
 for n,err in checks.values():assert n>0 and err<1e-12
 return checks
def value(d,a,b,t,w):
 i=idx(a,b,t,w)
 return complex(d[i],d[i+1])
def pool(d,lo,hi,t):
 rec=[{}, {}, {}]
 for a,b in pairs:
  cols=[[],[],[]]
  for w in range(lo,hi+1):
   x=value(d,a,b,t,w)
   y=x-value(d,-1,b,t,w)
   z=y-(value(d,a,-1,t,w)-value(d,-1,-1,t,w))
   for v,r in zip(cols,(x,y,z)):v.append(r)
  for q,x in zip(rec,cols):
   z=sum(v*v for v in x)/len(x)
   q[a,b]=(math.sqrt(abs(z)),3*round(cmath.phase(z)*5/math.tau)%5,z)
 return rec
def measure(q,tau):
 direct=[(a,b,z[0],z[1]) for (a,b),z in q.items() if min(a,b)>=0]
 null=[v[0] for (a,b),v in q.items() if min(a,b)<0]
 hits=sum(m>tau and pred==a*b%5 for a,b,m,pred in direct)
 false=sum(m>tau for m in null)
 return dict(hits=hits,nz=sum(a*b>0 and m>tau and pred==a*b%5 for a,b,m,pred in direct),
 missing=sum(m<=tau for a,b,m,pred in direct),false=false,passed=hits==25 and not false)
def panel(profile,sign):
 d=data(profile,sign)
 checks=cone(d,data(0,sign),profile) if profile else {}
 groups=[];raw=[]
 for label,(lo,hi) in ranges.items():
  for n,method in enumerate(('direct','Bsub','connected')):
   groups.append(dict(window=label,method=method,history=[]))
  for time in range(1,31):
   rec=pool(d,lo,hi,time+2)
   for group,q in zip(groups[-3:],rec):
    for key,(mag,pred,z) in q.items():
     raw.append((profile,sign,label,group['method'],time,*key,z.real,z.imag,mag,pred))
    amps=[v[0] for k,v in q.items() if min(k)>=0]
    null=[v[0] for k,v in q.items() if min(k)<0]
    group['history'].append(dict(t=time,minimum=min(amps),median=statistics.median(amps),maximum=max(amps),
        null_max=max(null),scores=[measure(q,tau) for tau in thresholds]))
 for g in groups:
  g['passes']=[[r['t'] for r in g['history'] if r['scores'][k]['passed']] for k in range(3)]
  z=g['history'][19]
  if g['window']=='outside':print(profile,sign,g['method'],z['scores'][1],*[f"{z[k]:.3g}" for k in ('minimum','maximum','null_max')],g['passes'][1])
 return dict(profile=profile,sign=sign,checks=checks,groups=groups),raw
if __name__=='__main__':
 import csv
 panels=[];rows=[]
 for pr in (0,1,2):
  for sign in signs:
   if not Path(f'{pr}.{sign}.bin').exists():continue
   v,x=panel(pr,sign);panels.append(v);rows+=x
 if len(panels)==9:
  with open('pooled.csv','w',newline='') as f:
   w=csv.writer(f);w.writerow(['profile','source_sign','window','method','post_A_tick','a','b','Qreal','Qimag','root_magnitude','prediction_before_threshold']);w.writerows(rows)
  Path('results.json').write_text(json.dumps(dict(replication=errors,thresholds=thresholds,panels=panels,sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path('.').glob('*.bin'))}),indent=1,allow_nan=False)+'\n')

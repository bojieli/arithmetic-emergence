from pathlib import Path
import math,json,cmath,sys,struct,hashlib,statistics
labels=['exact','binary32','step15','step14','step13','half','half-off','bias14','bias13']
def read(path):
 with Path(path).open('rb') as f:
  while line:=f.readline():
   h=list(map(float,line.split()))
   p=[complex(x,y) for x,y in struct.iter_unpack('<dd',f.read(16*2601))]
   assert len(p)==2601
   yield h,p
def precheck():
 ref={tuple(map(int,h[:4])):(h,p) for h,p in read('../../round67/autonomous/1-35.bin')}
 d=[]
 for h,p in read('0.bin'):
  H,P=ref[tuple(map(int,h[:4]))]
  assert len(h)==53 and all(h[18+7*i:23+7*i]==H[18+5*i:23+5*i] for i in range(5))
  d.extend(abs(x-y) for x,y in zip(h[:18],H[:18]));d.extend(abs(x-y) for x,y in zip(p,P))
 assert len(d)==40*(2601+18) and max(d)<1e-7
 print('reference residual',max(d));return max(d)
if __name__=='__main__':
 overlap=precheck()
 if '--check' in sys.argv:sys.exit()
from functools import lru_cache
@lru_cache(None)
def support(center,amplitude=None):
 r2=100+1e-9 if amplitude is None else min(100+1e-9,10*math.log(amplitude**2/(2e-9)))
 count=0
 for x in range(-50,51):
  for w in range(math.floor(center)-51,math.floor(center)+52):
   rem=(r2/.04)-x*x-(w-center)**2
   if rem>=0:count+=2*int(math.sqrt(rem))+1
 return count
def decode(q):
 return 3*round(5*cmath.phase(q)/math.tau)%5 if abs(q)>1e-24 else None
def load(rule):
 fname=f'{rule}.bin' if rule else '../../round67/autonomous/1-35.bin'
 data={};events=[]
 for h,p in read(fname):
  blank,a,m,t=map(int,h[:4])
  if m==1:continue
  assert all(map(math.isfinite,h))
  assert len(h)==(53 if rule else 43)
  total,local,fixed,mirror,plane,disk=h[8:14]
  assert abs(sum(abs(x)**2 for x in p)-disk)<1e-8 and abs(sum(p)-complex(*h[16:18]))<1e-8
  q=sum(x*x for x in p);v=decode(q)
  target=(a if m in (0,2) else None) if t==212 else (None if m==4 else a if m==2 else -a%5)
  x=dict(blank=blank,a=a,mode=m,t=t,pred=v,target=target,correct=v==target,magnitude=abs(q),disk=disk,total=total,local=local,fixed=fixed,mirror=mirror)
  data[blank,a,m,t]=x
  if t!=212:continue
  for j in range(5):
   r=h[18+7*j:25+7*j] if rule else h[18+5*j:23+5*j]
   if not rule:r=r+[r[0],r[2]]
   b0,a0,b1,a1,silent,in0,in1=map(int,r)
   intended=active=miss=fp=0
   for k,used,trigger,inside in [(0,m in (0,2),b0,in0),(1,m in (0,3),b1,in1)]:
    n=support(h[4+k])
    assert inside<=n and trigger>=inside
    if used:
     intended+=n;active+=inside;miss+=n-inside;fp+=trigger-inside
     if rule in (0,1,2):assert trigger==inside==n
     if rule==5:assert trigger==inside==support(h[4+k],.005)
    else:silent+=trigger
   if m in (0,2):source=a0
   else:source=0;silent+=a0
   if m in (0,3):source+=a1
   else:silent+=a1
   if rule in (0,1,2,3,5,6,7):assert fp==silent==source==0
   if rule==8:assert silent==515*150*150*300
   events.append(dict(blank=blank,a=a,mode=m,phase=j,intended=intended,true=active,missed=miss,b_outside=fp,a_false=source,silent_false=silent))
 assert len(data)==(10 if rule in (7,8) else 130)
 out=[]
 for bl in (0,1):
  def subset(mode,pre=False):
   return [v for (b,a,m,t),v in data.items() if b==bl and m==mode and (t==212)==pre]
  writes=subset(0);solos=subset(3);old=subset(2);pre=subset(2,True)
  scores=dict(label=labels[rule],blank=bl,pre=sum(x['correct'] for x in pre),old=sum(x['correct'] for x in old),solitary=sum(x['correct'] for x in solos),correct=sum(x['correct'] for x in writes),
   primary=sum(x['correct'] for x in writes if x['t']==424),missing=sum(x['pred']==None for x in writes),
   controlled=sum(x['correct'] and data[bl,x['a'],2,212]['correct'] and data[bl,x['a'],2,x['t']]['correct'] and data[bl,x['a'],3,x['t']]['correct'] for x in writes),
   joint=sum(x['correct'] and x['local']>max(.5*x['total'],2*x['fixed'],2*x['mirror'],data[1,x['a'],0,x['t']]['local']) for x in writes) if not bl else None,
   noinput_readable=sum(x['pred']!=None for x in subset(4)+subset(4,True)))
  for k in ('intended','true','missed','b_outside','a_false','silent_false'):
   scores[k]=sum(x[k] for x in events if x['blank']==bl)
  scores['silent_only']=sum(x['silent_false'] for x in events if x['blank']==bl and x['mode']==4)
  out.append(scores)
  print(labels[rule],bl,*[scores[k] for k in ('correct','controlled','primary','joint','missed','b_outside','a_false','silent_false','silent_only')])
 return dict(rule=rule,summary=out,events=events,records=list(data.values()))
if __name__=='__main__':
 result=[load(i) for i in range(9) if Path(f'{i}.bin').exists()]
 if len(result)==9:
  Path('results.json').write_text(json.dumps(dict(reference=overlap,sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('.').glob('?.bin')},panels=result),indent=1,allow_nan=False)+'\n')

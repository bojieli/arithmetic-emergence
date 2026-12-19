from pathlib import Path
import math,json,cmath,sys,struct,hashlib,statistics
labels=['off','C','A','B','D']
def read(path):
 with Path(path).open('rb') as f:
  while line:=f.readline():
   h=list(map(float,line.split()))
   p=[complex(x,y) for x,y in struct.iter_unpack('<dd',f.read(16*2601))]
   assert len(p)==2601
   yield h,p
def precheck():
 ref={tuple(map(int,h[:4])):(h,p) for h,p in read('../../round64/adaptive/35.bin') if h[2]==0}
 d=[]
 for h,p in read('0-35.bin'):
  H,P=ref[tuple(map(int,h[:4]))]
  assert len(h)==43 and sum(h[18:])==0
  d.extend(abs(x-y) for x,y in zip(h[:18],H[:18]));d.extend(abs(x-y) for x,y in zip(p,P))
 assert len(d)==40*(2601+18) and max(d)<1e-7
 print('reference residual',max(d));return max(d)
if __name__=='__main__':
 overlap=precheck()
 if '--check' in sys.argv:sys.exit()
def decode(q):return 3*round(5*cmath.phase(q)/math.tau)%5 if abs(q)>1e-24 else None
def load(rule,speed):
 source=Path(f'{rule}-{speed}.bin')
 modes={0:0,6:1,12:2,5:3}
 data={};history={}
 for h,p in read(source if rule else f'../../round64/adaptive/{speed}.bin'):
  blank,a,m,t=map(int,h[:4])
  if not rule:
   if m not in modes:continue
   m=modes[m]
  else:assert len(h)==43
  assert all(map(math.isfinite,h))
  total,local,fixed,mirror,plane,disk=h[8:14]
  assert abs(sum(abs(x)**2 for x in p)-disk)<1e-8 and abs(sum(p)-complex(*h[16:18]))<1e-8
  q=sum(z*z for z in p);v=decode(q)
  if t==212:target=a if m<3 else None
  else:target=(a*[4,2,1,4][m])%5 if m<4 else None
  dw=h[7]-(h[4] if t==212 else h[5])
  sep=min(abs(math.remainder(.2*k*dw,60)) for k in (1,2))
  row=dict(blank=blank,a=a,mode=m,t=t,elapsed=(t-214)//5 if t>212 else None,
           centers=h[4:8],pred=v,target=target,correct=v==target,old=v==a,total=total,local=local,
           fixed=fixed,mirror=mirror,share=local/total if total>1e-24 else None,
           magnitude=abs(q),coherence=abs(q)/disk if disk>1e-24 else None,separation=sep,eligible=sep>10)
  key=blank,a,m
  if rule:
   events=[list(map(int,h[18+i*5:23+i*5])) for i in range(5)]
   if key in history:assert events==history[key]
   history[key]=events
  data[blank,a,m,t]=row
 assert len(data)==(170 if rule else 160)
 for (blank,a,m,t),v in data.items():
  if not blank:
   v['spatial']=v['eligible'] and v['share']!=None and v['share']>.5 and v['local']>max(2*v['fixed'],2*v['mirror'],data[1,a,m,t]['local'])
   if m<=1 and t>212:
    v['controlled']=v['correct'] and data[0,a,2,212]['correct'] and data[0,a,2,t]['correct'] and data[0,a,3,t]['correct']
 summaries=[]
 for blank in (0,1):
  for m in range(5 if rule else 4):
   for t in (212,394,424,454,514):
    rows=[x for k,x in data.items() if k[0]==blank and k[2:]==(m,t)]
    sums=dict(blank=blank,mode=m,t=t,pred=[x['pred'] for x in rows],n=len(rows),
       correct=sum(x['correct'] for x in rows),missing=sum(x['pred']==None for x in rows),
       old=sum(x['old'] for x in rows),eligible=sum(x['eligible'] for x in rows),
       controlled=sum(x['controlled'] for x in rows) if 'controlled' in rows[0] else None,
       joint=sum(x['correct'] and x['spatial'] for x in rows) if not blank else None,
       min_signal=min(x['magnitude'] for x in rows),max_signal=max(x['magnitude'] for x in rows))
    summaries.append(sums)
 counts=[]
 for (b,a,m),events in history.items():
  for j,v in enumerate(events):
   missed=sum(n==0 for n,expected in zip([v[0],v[2]],[m in (0,1,2),m in (0,1,3)]) if expected)
   false=v[1]+v[3]+v[4]+(v[0] if m in (3,4) else 0)+(v[2] if m in (2,4) else 0)
   counts.append(dict(blank=b,a=a,mode=m,phase=j,events=v,premature=false,missing_writes=missed))
 print(labels[rule],speed,'false',sum(c['premature'] for c in counts))
 for m in range(4):
  cases=[x for x in summaries if not x['blank'] and x['mode']==m and x['t']>212]
  print(m,[x['correct'] for x in cases],sum(x['joint'] for x in cases),sum(x['controlled'] or 0 for x in cases))
 return dict(rule=labels[rule],speed=speed,events=counts,summary=summaries,records=list(data.values()))
if __name__=='__main__':
 specs=[(0,35),(0,27),(1,35),(2,35),(3,35),(4,35),(1,27)]
 panels=[load(i,s) for i,s in specs if i==0 or Path(f'{i}-{s}.bin').exists()]
 if len(panels)==len(specs):
  Path('results.json').write_text(json.dumps(dict(overlap=overlap,sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('.').glob('*.bin')},panels=panels),indent=1,allow_nan=False)+'\n')

from pathlib import Path
import struct,json,math,cmath,sys,hashlib,statistics
def read(path):
 with Path(path).open('rb') as f:
  while line:=f.readline():
   h=list(map(float,line.split()));p=[complex(x,y) for x,y in struct.iter_unpack('<dd',f.read(16*2601))]
   assert len(p)==2601
   yield h,p
def precheck():
 ref={tuple(map(int,h[:4])):(h,p) for h,p in read('../../round61/twopass/0.bin')}
 d=[]
 for h,p in read('1.bin'):
  blank,a,m,t=map(int,h[:4])
  assert m in (0,5) and len(h)==58
  if t==514:continue
  H,P=ref[blank,a,int(m==5),t]
  d.extend(abs(x-y) for x,y in zip(h[4:18],H[4:]));d.extend(abs(x-y) for x,y in zip(p,P))
 assert len(d)==64*(2601+14) and max(d)<1e-7
 print('R61 max',max(d));return max(d)
if __name__=='__main__':
 overlap=precheck()
 if '--check' in sys.argv:sys.exit()
mask_names=['untouched','energy5','energy10','translated5','translated10','solitary']
def decode(z):
 return 3*round(5*cmath.phase(z)/math.tau)%5 if abs(z)>1e-24 else None
def analyze(file):
 records={};actions={}
 for h,p in read(file):
  assert len(h)==58 and all(map(math.isfinite,h))
  blank,a,m,t=map(int,h[:4]);total,local,fixed,mirror,plane,disk=h[8:14]
  assert abs(sum(abs(x)**2 for x in p)-disk)<1e-8 and abs(sum(p)-complex(*h[16:18]))<1e-8
  q=sum(x*x for x in p);v=decode(q)
  b=4 if m<6 else 2 if m<12 else None
  tag=mask_names[m%6]
  target=(None if tag=='solitary' else a) if t==212 else (a if b==None else a*b%5)
  measurements=[]
  for phase in range(5):
   E,F,delta,variation,mass,change,wout,dout=h[18+phase*8:26+phase*8]
   assert abs((F-E)-delta)<1e-7*max(1,E)
   assert variation>=abs(delta)-1e-8
   if m%6 in (0,5):assert delta==variation==change==mass==0
   measurements.append(dict(phase=phase,before=E,after=F,signed=delta,absolute=abs(delta),variation=variation,
     fractional=variation/E if E>0 else None,weight=mass,change=change,outside_weight=wout,outside_change=dout))
   assert 0<=wout<=mass+1e-5 and 0<=dout<=change+1e-8
  key=blank,a,m
  if t==212:actions[key]=measurements
  else:assert actions[key]==measurements
  x=dict(blank=blank,a=a,mode=m,mask=tag,b=b,t=t,elapsed=(t-214)//5 if t>212 else None,pred=v,target=target,
         correct=v==target,stale=v==a,share=local/total if total>1e-24 else None,total=total,local=local,fixed=fixed,mirror=mirror,
         disk=disk,magnitude=abs(q),values=[q.real,q.imag],w=h[7])
  dw=h[7]-(h[4] if t==212 else h[5])
  x['separation']=min(abs(math.remainder(.2*k*dw,60)) for k in (1,2))
  x['eligible']=x['separation']>10
  records[blank,a,m,t]=x
 return records,actions
def main(overlap,speed):
 data,cost=analyze(f'{speed}.bin');small,_=analyze('1.bin')
 assert len(data)==600 and len(cost)==120
 err=max(abs(x[k]-data[key][k]) for key,x in small.items() for k in ('magnitude','total','local','disk')) if speed==35 else 0
 assert err<1e-7
 costs=[];matches=[]
 for bl in (0,1):
  for m in (0,1,2,3,4,5):
   items=[y for a in (1,2,3,4) for y in cost[bl,a,m]]
   def avg(k):return statistics.mean(x[k] for x in items) if items[0][k]!=None else None
   summary=dict(blank=bl,mask=mask_names[m],**{k:avg(k) for k in items[0] if k!='phase'})
   costs.append(summary)
   print('cost',bl,m,summary)
   for a in range(1,5):
    other=[m+6]+([m+12] if m<3 else [])
    for j,y in enumerate(cost[bl,a,m]):
     if m in (1,2):matches.append(abs(y['weight']-cost[bl,a,m+2][j]['weight']))
     for n in other:
      for k in ('before','after','signed','absolute','variation','weight','change'):
       assert abs(y[k]-cost[bl,a,n][j][k])<1e-7*max(1,abs(y[k]))
 assert max(matches)<1e-5
 groups=[]
 for bl in (0,1):
  for m in range(15):
   target=4 if m<6 else 2 if m<12 else None
   for t in (394,424,454,514):
    rows=[data[bl,a,m,t] for a in range(1,5)]
    for x in rows:
     a=x['a']
     if not bl:
      blank=data[1,a,m,t]
      x['spatial']=x['eligible'] and x['share']>.5 and x['local']>max(2*x['fixed'],2*x['mirror'],blank['local'])
      x['blank_ratio']=x['local']/blank['local']
     if target!=None:
      x['solitary_correct']=data[bl,a,5 if m<6 else 11,t]['correct']
      x['old_correct']=data[bl,a,12,t]['correct']
      x['comparison']=data[bl,a,12,212]['correct'] and x['correct'] and x['solitary_correct'] and x['old_correct']
    out=dict(eligible=rows[0]['eligible'],separation=rows[0]['separation'],blank=bl,mode=m,mask=mask_names[m%6],b=target,time=rows[0]['elapsed'],pred=[x['pred'] for x in rows],
     correct=sum(x['correct'] for x in rows),stale=sum(x['stale'] for x in rows),min_share=min(x['share'] for x in rows),
     comparison=sum(x['comparison'] for x in rows) if target!=None else None,joint=sum(x['spatial'] and x['correct'] for x in rows) if not bl else None)
    groups.append(out)
    if t==424:print(bl,m,out['pred'],out['correct'],out['comparison'],out['joint'])
 diag=list(map(float,Path(f'{speed}.log').read_text().strip().splitlines()[-1].split()[-2:]))
 assert len(diag)==2 and max(diag)<1e-10
 unchanged=[]
 if speed==35:
  for (h,p),(k,z) in zip(read('../../round63/projection/0.bin'),read('35.bin')):
   assert h[:8]==k[:8]
   if h[2] in (0,5,6,11,12) or h[3]==212:
    unchanged.append(max(max(abs(x-y) for x,y in zip(h[:18],k[:18])),max(abs(x-y) for x,y in zip(p,z))))
  assert len(unchanged)==280 and max(unchanged)<1e-7
 return dict(speed=speed/100,audit=diag,unchanged_count=len(unchanged),max_delta=max(unchanged,default=None),archive=overlap,repeat=err if speed==35 else None,max_weight_difference=max(matches),
    sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('.').glob('*.bin')},cost=costs,summary=groups,records=list(data.values()),
    work=[dict(blank=b,a=a,mode=m,scans=y) for (b,a,m),y in cost.items()])
if __name__=='__main__':
 results=[main(overlap,v) for v in (35,27) if Path(f'{v}.bin').exists()]
 if len(results)==2:Path('results.json').write_text(json.dumps(results,indent=1,allow_nan=False)+'\n')

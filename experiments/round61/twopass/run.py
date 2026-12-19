"""Five synchronized phase scans, no old-message subtraction."""
from pathlib import Path
import json,math,cmath,sys,struct,hashlib
def read(path):
 with Path(path).open('rb') as stream:
  while line:=stream.readline():
   h=list(map(float,line.split()))
   d=[complex(a,b) for a,b in struct.iter_unpack('<dd',stream.read(51*51*16))]
   assert len(d)==2601
   yield h,d
def precheck():
 ref={int(h[2]):(h,d) for h,d in read('../../round60/orientation/0-150.bin') if int(h[5])==210}
 err=[];null=[]
 for h,d in read('1.bin'):
  blank,a,mode,t=map(int,h[:4])
  if t!=212:continue
  H,D=ref[blank]
  if mode==0:
   err.extend([abs(x-y) for x,y in zip(h[8:],H[10:])]+[abs(x-y) for x,y in zip(d,D)])
  else:null.extend([abs(z) for z in d]+[abs(h[8])])
 assert len(err)==2*(10+2601) and len(null)==5204
 print('reproduction',max(err),'missing input',max(null))
 assert max(err)<1e-7 and max(null)<1e-15
 return dict(reference=max(err),null=max(null))
if __name__=='__main__':
 checks=precheck()
 if '--check' in sys.argv:sys.exit()
modes=['overwrite','second_only','old_only','repeat','flip_a','flip_a_only','shift_pi']
def decode(q):
 return 3*round(5*cmath.phase(q)/math.tau)%5 if abs(q)>1e-24 else None
def score(fname):
 out={}
 for h,pix in read(fname):
  blank,a,mode,t=map(int,h[:4]);total,local,fixed,mirror,plane,disk=h[8:14]
  assert len(h)==18 and all(map(math.isfinite,h))
  assert abs(sum(abs(x)**2 for x in pix)-disk)<1e-8 and abs(sum(pix)-complex(*h[-2:]))<1e-8
  q=sum(x*x for x in pix);v=decode(q)
  target=(None if mode in (1,5) else a) if t==212 else (a if mode in (2,3) else (-a)%5)
  key=blank,a,mode,t
  out[key]=dict(blank=blank,a=a,mode=modes[mode],tick=t,elapsed=(t-214)//5 if t>212 else None,total=total,local=local,fixed=fixed,mirror=mirror,
    share=local/total if total>1e-24 else None,disk=disk,signal=[q.real,q.imag],magnitude=abs(q),coherence=abs(q)/disk if disk>1e-24 else None,
    pred=v,target=target,old=v==a,new=v==(-a)%5,correct=v==target,positions=h[4:8])
 return out
if __name__=='__main__':
 rows=score('0.bin');pilot=score('1.bin')
 assert len(rows)==224 and len(pilot)==16
 delta=max(abs(q[f]-rows[k][f]) for k,q in pilot.items() for f in ('total','local','magnitude','disk'))
 assert delta<1e-7
 checks['repeat']=delta
 out=[]
 for blank in (0,1):
  for mode,name in enumerate(modes):
   for t in (212,394,424,454):
    cases=[rows[blank,a,mode,t] for a in range(1,5)]
    for a,r in enumerate(cases,1):
     if t==212:
      base=rows[blank,a,1 if mode in (1,5) else 0,t]
      assert abs(r['magnitude']-base['magnitude'])<1e-10
     if not blank and r['share']!=None:
      r['blank_win']=r['local']>rows[1,a,mode,t]['local']
      r['spatial']=r['blank_win'] and r['share']>.5 and r['local']>2*max(r['fixed'],r['mirror'])
    z=dict(blank=blank,mode=name,t=t,correct=sum(x['correct'] for x in cases),old=sum(x['old'] for x in cases),new=sum(x['new'] for x in cases),
         pred=[r['pred'] for r in cases],share=[r['share'] for r in cases],joint=sum(r['correct'] and r.get('spatial',False) for r in cases) if not blank else None)
    out.append(z)
    print(blank,name,t,z['pred'],z['correct'],z['joint'],[round(x,3) if x!=None else None for x in z['share']])
 comparisons=[]
 for t in (394,424,454):
  group=[]
  for a in range(1,5):
   g=[rows[0,a,i,t] for i in range(7)]
   passes=rows[0,a,0,212]['correct'] and all(y['correct'] for y in g[:3])
   group.append(dict(a=a,passed=passes,solitary=g[1]['correct'],old_survives=g[2]['correct'],overwrite=g[0]['correct']))
  comparisons.append(dict(t=t,cases=group,passed=sum(r['passed'] for r in group)))
 print(comparisons)
 Path('results.json').write_text(json.dumps(dict(checks=checks,sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('.').glob('?.bin')},comparisons=comparisons,summary=out,records=list(rows.values())),indent=1,allow_nan=False)+'\n')

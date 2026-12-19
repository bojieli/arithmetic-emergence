from pathlib import Path
from math import hypot,remainder
import json,sys
def analyze(d,big):
 data={};work={};period=100 if big else 60
 for line in Path(f'axis{d}_extended{big}.txt').read_text().splitlines():
  if line.startswith('E '):
   D,E,j,k,s,b,e,target,f,cost,lo,hi=map(float,line[2:].split())
   assert D==d and E==big and target>0 and abs(cost/target-1)<1e-7
   if not k:assert e-b==target
   else:assert lo<cost<hi and target==work[j,0,s]['cost']
   work[j,k,s]=dict(cost=cost,target=target,scale=f,uncalibrated=e,background=b,relative_error=cost/target-1)
   continue
  D,E,j,k,r,shift,z,phase,t,x,w,A,B,xp,yp,xn,yn,tag,neutral,local,nc,fixed,nf,mirror,nm=map(float,line.split())
  assert D==d and E==big and r==4+4*j
  src=complex(A,B)
  signed=[2*(complex(xp,yp)/src).real,-2*(complex(xn,yn)/src).real]
  seq=data.setdefault((j,k),[])
  assert t==12*len(seq)
  orig=seq[0] if seq else dict(x=x,w=w,tag=tag)
  sep=min(hypot(remainder(m*(x-orig['x']),period),remainder(m*(w-orig['w']),period)) for m in (1,2))
  seq.append(dict(t=t,x=x,w=w,sep=sep,tag=tag,local=local,share=local/tag,gain=local/orig['tag'],fixed=fixed/tag,mirror=mirror/tag,pilot=abs(src),margin=min(signed)))
 assert len(work)==8 and len(data)==4
 out=[]
 for j in (0,1):
  a=data[j,0];b=data[j,1]
  assert len(a)==len(b)==(11 if big else 6)
  for u,v in zip(a,b):
   assert u['x']==v['x'] and u['w']==v['w']
   u['ratio']=u['local']/v['local'];u['excess']=u['local']-v['local']
   u['fraction_ratio']=u['share']/v['share']
   u['pass']=u['sep']>10 and u['margin']>.25 and u['pilot']>=.0004 and u['share']>=.5 and u['gain']>=.25 and u['share']>2*max(u['fixed'],u['mirror']) and u['excess']>0
  for u in a[-3:]:assert u['sep']>10
  record=dict(axis=d,big=big,R=4+j*4,work=[work[j,k,s] for k in [0,1] for s in [0,1]],carrier=a,blank=b,passed=all(u['pass'] for u in a[-3:]),double=all(u['fraction_ratio']>2 for u in a[-3:]))
  out.append(record)
  print(d,big,record['R'],record['passed'],record['double'],*[round(min(u[x] for u in a[-3:]),5) for x in ('ratio','excess','share','gain','margin','fraction_ratio')])
 return out
if __name__=='__main__':
 rows=[]
 for big in (1,0):
  for d in range(3):
   if '--partial' in sys.argv and not Path(f'axis{d}_extended{big}.txt').exists():continue
   rows.extend(analyze(d,big))
 if '--partial' not in sys.argv:
  diff=max(abs(u['share']-v['share']) for a,b in zip(rows[:6],rows[6:]) for name in ['carrier','blank'] for u,v in zip(a[name],b[name]))
  print('max shared-time share difference',diff)
  Path('results.json').write_text(json.dumps(dict(rows=rows,box_difference=diff),indent=1))

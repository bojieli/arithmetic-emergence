from pathlib import Path
import json,math,cmath,sys
def load(m):
 obs={}
 for line in Path(f'{m}.txt').read_text().splitlines():
  v=line.split()
  M,blank,a,b,t=map(int,v[:5]);s,c,*vals=map(float,v[5:])
  assert M==m and len(vals)==10
  sep=min(abs(.2*math.remainder(k*(c-s),2*m)) for k in [1,2])
  assert sep>10,sep
  phase=complex(*vals[-2:])
  pred=3*round(5*cmath.phase(phase*phase)/(2*math.pi))%5 if abs(phase)>1e-12 else None
  fields=[]
  for i in [0,4]:
   tot,local,fix,mirror=vals[i:i+4]
   assert tot>=local+fix+mirror-1e-10
   fields.append(dict(tot=tot,local=local,fixed=fix,mirror=mirror,share=local/tot))
  obs[blank,a,b,t]=dict(a=a,b=b,t=t,blank=blank,m=m,sep=sep,values=vals[-2:],correct=pred==a*b%5,volume=fields[0],plane=fields[1])
 assert len(obs)==450
 for key,h in obs.items():
  for n in ('volume','plane'):
   f=h[n];z=obs[1,*key[1:]][n]
   f['pass']=h['correct'] and f['share']>.5 and f['local']>max(z['local'],2*f['fixed'],2*f['mirror'])
 return obs
o=load(150)
deltas=[]
for line in Path('../../round58/finite/samples.txt').read_text().splitlines():
 v=line.split();m,r,blank,a,b,t=map(int,v[:6])
 if (m,r)!=(150,10) or t not in (180,240):continue
 z=o[blank,a,b,t];x,y,total,loc,fix,mir=map(float,v[6:])
 deltas.extend([abs(z['values'][0]-x),abs(z['values'][1]-y),abs(z['plane']['share']-loc/total)])
assert len(deltas)==300 and max(deltas)<1e-7
print('overlap',max(deltas))
data=[o] if '--check' in sys.argv else [o,load(200)]
for records in data:
 for t in range(180,301,15):
  rows=[v for k,v in records.items() if not k[0] and k[-1]==t]
  print(rows[0]['m'],t//5,sum(r['correct'] for r in rows),*[sum(r[n]['pass'] for r in rows) for n in ('plane','volume')],min(r['volume']['share'] for r in rows))
if len(data)==2:
 dif=max(abs(r['volume']['share']-data[1][k]['volume']['share']) for k,r in o.items() if not k[0])
 print('max share change',dif)
 Path('results.json').write_text(json.dumps(dict(overlap=max(deltas),maxchange=dif,records=[r for obs in data for r in obs.values()]),indent=1))

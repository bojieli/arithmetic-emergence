from pathlib import Path
import math,json,cmath,sys
obs={}
partial='--partial' in sys.argv
for line in Path('samples.part' if partial else 'samples.txt').read_text().splitlines():
 l=line.split()
 if len(l)!=12 and partial:continue
 x,r,blank,a,b,t=map(int,l[:6]);A,B,total,local,fixed,mirror=map(float,l[6:])
 z=complex(A,B)
 k=None if abs(z)<=1e-12 else 3*round(cmath.phase(z*z)*5/(2*math.pi))%5
 key=x,r,blank,t
 obs.setdefault(key,[]).append(dict(a=a,b=b,k=k,z=[A,B],phase=cmath.phase(z),magnitude=abs(z),hit=k==a*b%5,local=local,fixed=fixed,mirror=mirror,total=total,share=local/total if total else 0))
out=[]
for (x,r,blank,t),rows in obs.items():
 if len(rows)<25 and partial:continue
 assert len(rows)==25
 rec=obs.get((x,r,1,t),[])
 for i,u in enumerate(rows):
  if len(rec)==25:
   assert (u['a'],u['b'])==(i//5,i%5)==(rec[i]['a'],rec[i]['b'])
   u['joint']=u['hit'] and u['share']>.5 and u['local']>max(rec[i]['local'],2*u['fixed'],2*u['mirror'])
 stats=dict(x=x,r=r,blank=blank,t=t,hits=sum(z['hit'] for z in rows),nonzero=sum(z['hit'] and bool(z['a']*z['b']) for z in rows),joint=sum(z.get('joint',False) for z in rows),minmag=min(z['magnitude'] for z in rows),abstain=sum(z['k']==None for z in rows))
 out.append(dict(stats=stats,rows=rows))
 print(x,r,blank,t,stats['hits'],stats['nonzero'],stats['joint'],stats['abstain'])
if not partial:
 assert len(out)==48
 Path('results.json').write_text(json.dumps(out,indent=1))

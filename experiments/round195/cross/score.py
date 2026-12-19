from run import *
import cmath,collections,gzip
levels=[abs(cmath.exp(1j*k*math.tau/5)+cmath.exp(.181j))for k in range(5)]
base=json.load(open('config.json'))['power']
def decide(z):
 i=min(range(5),key=lambda j:abs(levels[j]-z))
 if abs(levels[i]-z)<.09:return i
def decode(r):
 z=abs(complex(r[0],r[1]))/(.032*.01)
 est=[math.sqrt(x/y) for x,y in zip(r[2:],base,strict=True)]
 a,b=est[0]*est[1],est[2]*est[3]
 s=math.sqrt(max(0,2+(z*z-a*a-b*b)/(a*b)))
 return dict(raw=decide(z),corrected=decide(s),z=z,s=s,factors=est)
def score(rows,results):
 W=json.load(open('launch.json'))[1]
 groups=collections.defaultdict(list)
 for (name,j),r in zip(rows,results,strict=True):
  start,a,b,c,d,q,prep,m,nt,g=j[:10]
  tag=name if name!='controls'else str(m if g else 0)
  t=(a*b-c*d)%5 if g and m==15 else None
  assert len(r)%8==4
  ev=[]
  for i in range(0,len(r)-4,8):
   tick,ready=map(int,r[i:i+2]);assert bool(ready)==(tick-start>=792)
   z=decode(r[i+2:i+8]) if ready else dict(raw=None,corrected=None)
   if ready:
    z['err']=max(abs(x/(j[16+2*k]/W[2*k])-1)for k,x in enumerate(z['factors']))
   ev.append(dict(t=tick,ready=bool(ready),**z))
  groups[tag].append(dict(target=t,ev=ev,at=r[-4],other=r[-3],near=r[-2],peak=r[-1],start=start))
 for tag,u in groups.items():
  events=[e for x in u for e in x['ev']]
  print(tag,len(u),'events',len(events),'only797',sum([e['t'] for e in x['ev']]==[797]for x in u),'repeats or early',sum(e['t']!=797 for e in events),'not ready',sum(not e['ready']for e in events))
  print('max target err, min elsewhere, max factor err and peak',max(x['at']for x in u),min(x['other']for x in u),max((e.get('err',0)for e in events if e['t']==797),default=None),max(x['peak']for x in u))
  for key in ['raw','corrected']:
   outcomes=collections.Counter(('quiet' if e[key]==None else 'false') if x['target']==None else 'correct' if e[key]==x['target'] else 'silent' if e[key]==None else 'wrong' for x in u for e in x['ev'])
   print(key,outcomes,'on time and unique',sum(len(x['ev'])==1 and x['ev'][0]['t']==797 and x['ev'][0][key]==x['target']for x in u))
  if tag in ['main','long','matched']:
   print('late 6,400 available',*[sum(e['t']>=start+792 for e in events)for start in [6,400]],'max normalized error',max((abs(e['s']-levels[x['target']])for x in u for e in x['ev']if e['ready'] and e['t']==797),default=None))
 return groups
if __name__=='__main__':
 rows=list(design())
 groups=score(rows,map(json.loads,open('observations.jsonl')))
 Path('results.json').write_text(json.dumps(groups,separators=(',',':')))

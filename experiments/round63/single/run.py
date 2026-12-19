import math,cmath,json
from pathlib import Path
runs={}
for line in Path('samples.txt').read_text().splitlines():
 l=line.split()
 N,m,t,a,b=map(int,l[:5]);o,c,x,y,tot,local,fixed,mirror=map(float,l[5:])
 z=complex(x,y)
 pred=None if math.sqrt(abs(z))<=1e-12 else 3*round(cmath.phase(z)*5/(2*math.pi))%5
 key=N,m,t
 r=runs.setdefault(key,[])
 assert len(r)==5*a+b
 r.append(dict(a=a,b=b,mag=math.sqrt(abs(z)),phase=cmath.phase(z),pred=pred,ok=pred==a*b%5,tot=tot,local=local,fixed=fixed,mirror=mirror,share=local/tot if tot else 0,travel=math.remainder(c-o,N*.2)))
assert len(runs)==70
out=[]
for (N,m,t),rows in runs.items():
 assert len(rows)==25
 for j,r in enumerate(rows):
  blank=runs[N,1,t][j]['local']
  r['joint']=abs(r['travel'])>10 and r['ok'] and r['share']>.5 and r['local']>max(blank,2*r['fixed'],2*r['mirror'])
 stats=dict(N=N,mode=m,t=t,hits=sum(r['ok'] for r in rows),joint=sum(r['joint'] for r in rows),nonzero=sum(r['joint'] and r['a']*r['b']>0 for r in rows),abstain=sum(r['pred'] is None for r in rows),minimum=min(r['mag'] for r in rows),shares=[min(r['share'] for r in rows),max(r['share'] for r in rows)])
 if m==0 or t==600:print(N,m,t,stats['hits'],stats['joint'],stats['nonzero'],stats['abstain'],'%.2g'%stats['minimum'],*[round(x,3) for x in stats['shares']])
 out.append(dict(stats=stats,rows=rows))
Path('results.json').write_text(json.dumps(out,indent=1))

import math,json
from pathlib import Path
rows=[]
for line in Path('trials.txt').read_text().splitlines():
 n,d,g,b,a,q,t,*x=map(float,line.split())
 delta=[v-w for v,w in zip(x[:10:2],x[1:10:2])]
 first,p,u=x[10:]
 ref=4*math.sqrt(5)*.2**8*(.20890894205034952/d**2)**4
 if g==0:assert math.isclose(ref,p,rel_tol=1.e-13)
 rows.append(dict(n=n,d=d,g=g,b=b,a=a,q=q,t=t,first=first,returns=x[:10],early=max(map(abs,delta[:3])),stiff=max(abs(z-first) for z in x[:2]),pred=p,unit=u,observed=delta[3],error=abs(delta[3]-p),unit_error=abs(delta[3]-u),late=delta[4],gamma0=ref))
assert len(rows)==35
for k in ('stiff','early','error','unit_error'):
 print(k,max(v[k] for v in rows))
 if k!='unit_error':assert max(v[k] for v in rows)<1.e-13
for x in rows:
 if x['n']==45:
  y=next(v for v in rows if v['n']==25 and all(x[k]==v[k] for k in ('d','g','b','a','q','t')))
  print('size',x['b'],x['pred']-y['pred'],x['observed']-y['observed'])
 if x['d']==1 or x['g']==0:print(*(x[k] for k in ('b','a','q','t','pred','observed','error','unit_error')))
print('null',max(abs(x['late']) for x in rows if not x['t']))
Path('result.json').write_text(json.dumps(rows,indent=1))

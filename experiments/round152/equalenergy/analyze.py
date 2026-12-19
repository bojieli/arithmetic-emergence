import sys,json,math,statistics,struct
from pathlib import Path
from design import modes
data=json.loads(Path('predictions.json').read_text())
cal=json.loads(Path('reference.json').read_text())['lower']
def trial(rows):
 pos=[q[1]/q[0] for q in rows]
 v=[q[2]/q[0] for q in rows[:-1]]
 x=[.5*(a+b) for a,b in zip(pos,pos[1:])]
 grad=statistics.mean(q[8]/q[0] for q in rows[:-2])
 # R150 uses legacy R131 normalization to compare with older records.
 gscale=-.001*.000782253198350689/(4*math.pi*.04*(25+.20890894205034952)*30**2)
 grad_ratio=.001*grad/gscale
 return dict(dv=v[-1]-v[0],dx=x[-1]-x[0],gradient_ratio=grad_ratio,gradient=grad,Q=rows[0][0],
   drift=max(abs(q[0]/rows[0][0]-1) for q in rows),continuity=max(abs((b-a)*5-t) for a,b,t in zip(pos,pos[1:],v)),
   cut=max(abs((q[2]-q[3])/q[0]) for q in rows),tail=max(abs(q[9]/q[0]) for q in rows))
def read(i):
 c=data[i]; rows=Path(f'packet{i}.bin').read_bytes()
 assert len(rows)==len(modes)*42*11*8
 z=list(struct.iter_unpack('<11d',rows))
 logs=Path(f'packet{i}.log').read_text().splitlines()
 E=float(next(q for q in logs if q.startswith("energy ")).split()[1])
 m=[(int(s.split()[1])//5,int(s.split()[2])) for s in logs if s.startswith('trial ')]
 assert m==modes
 S=[float(s.split()[2]) for s in logs if s.startswith('strength ')]
 records={}
 for j,(d,m) in enumerate(modes):
  records.setdefault(d,{})[m]=trial(z[j*42:j*42+42])
 result={}
 for d,w in records.items():
  m=w[1]; f=c['calculations'][str(d)]['forecasts']
  err={k:{q:m[q]/u-1 for q,u in v.items()} for k,v in f.items()}
  result[d]=dict(active=m,free=w[0],neutral=w[2],errors=err,free_fraction=abs(w[0]['dv']/m['dv']),projection=w[2]['dv']/m['dv']-1)
 return dict(energy=E,energy_error=E/data[0]['energy']-1,initial_source=S[0]*.008,initial_error=S[0]*.008/(.032*c['bond'])-1,
   end_source=S[-1]*.008,high=c['high'],width=c['width'],a=c['amp'],results=result)
def run():
 r={i:read(i) for i in range(len(data)) if Path(f'packet{i}.bin').exists()}
 holdout=[v for i,z in r.items() for d,v in z['results'].items() if (i,d)!=(0,30)]
 stats={}
 for k in ('point','energy','source'):
  stats[k]={}
  for q in ('dv','dx','gradient_ratio'):
   a=[abs(v['errors'][k][q]) for v in holdout]
   if a:stats[k][q]=dict(max=max(a),median=statistics.median(a),passes=sum(x<=.20 for x in a),total=len(a))
 pair=[]
 for i,j in [(2,5),(0,6),(3,7)]:
  if i in r and j in r:
   for d in (24,30,36):
    a,b=[r[u]['results'][d]['active']['dv'] for u in (i,j)]
    pair.append(dict(width=r[i]['width'],distance=d,ratio=b/a,symmetric=2*abs(a-b)/(abs(a)+abs(b))))
 controls={}
 if r:
  trials=[v for z in r.values() for v in z['results'].values()]
  controls=dict(energy=max(abs(x['energy_error']) for x in r.values()),initial_source=max(abs(x['initial_error']) for x in r.values()),
    free=max(x['free_fraction'] for x in trials),charge=max(x[m]['drift'] for x in trials for m in ['active','free','neutral']),
    continuity=max(x[m]['continuity'] for x in trials for m in ['active','free','neutral']),
    neutral_pass=sum(abs(x['projection'])<.05 for x in trials),neutral_max=max(abs(x['projection']) for x in trials),
    reference=r[0]['results'][30]['active']['dv']/cal['dv']-1)
 return dict(cases=r,summary=stats,controls=controls,pairs=pair)
if __name__=='__main__':
 a=run();Path('results.json').write_text(json.dumps(a,indent=2)+'\n')
 for i,v in a['cases'].items():
  print(i,v['energy_error'],v['initial_error'],[(d,round(x['active']['dv']/cal['dv'],6),round(x['errors']['source']['dv'],4)) for d,x in v['results'].items()])
 print(a['summary'],a['controls'])

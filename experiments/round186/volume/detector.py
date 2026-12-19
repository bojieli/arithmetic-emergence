import sys,json,math,statistics,struct
from pathlib import Path
from launch import modes
data=json.loads(Path('predictions.json').read_text())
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
 ref=data[i//2]["ref"]; n=40*ref+2
 rows=Path(f'packet{i}.bin').read_bytes()
 assert len(rows)==len(modes)*n*11*8
 z=list(struct.iter_unpack('<11d',rows))
 logs=Path(f'packet{i}.log').read_text().splitlines()
 E=float(next(q for q in logs if q.startswith('energy ')).split()[1])
 S=[float(s.split()[2]) for s in logs if s.startswith('strength ')]
 m=[(int(s.split()[1])//5//ref,int(s.split()[2])) for s in logs if s.startswith('trial ')]
 assert m==modes
 c=data[i//2];J=.032*c['blend' if i%2 else 'full']
 records={}
 for j,(d,m) in enumerate(modes):records.setdefault(d,{})[m]=trial(z[j*n:j*n+n])
 for d,v in records.items():v['response']=v[1]['dv']-v[0]['dv']
 return dict(dv=records,energy_error=E/c['energy']-1,quadratic_error=S[0]*.008/J-1,final_source=S[-1]*.008/J)

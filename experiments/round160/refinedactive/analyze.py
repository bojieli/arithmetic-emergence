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
def main():
 exp={i:read(i) for i in range(2*len(data)) if Path(f'packet{i}.bin').exists()}
 out=dict(cases=exp)
 if not exp:return
 sub=[z[m] for v in exp.values() for z in v['dv'].values() for m in (0,1)]
 out['checks']=dict(charge=max(z['drift'] for z in sub),continuity=max(z['continuity'] for z in sub),energy=max(abs(v['energy_error']) for v in exp.values()),bond=max(abs(v['quadratic_error']) for v in exp.values()))
 def value(k,d,raw=False):
  v=exp[k]['dv'][d];return v[1]['dv'] if raw else v['response']
 def norm(i,d,raw=False):return value(i,d,raw)/value((i//8)*8+i%2,d,raw)
 out['trials']=[]
 for i in [1,2,3,5,6,7]:
  if 2*i+1 not in exp:continue
  for d,m in modes[::2]:
   a=norm(2*i,d);b=norm(2*i+1,d)
   z=b/a;cfg=data[i]
   out['trials'].append(dict(fraction=cfg['fraction'],d=d,ref=cfg['ref'],full=a,blend=b,D=z,raw=norm(2*i+1,d,True)/norm(2*i,d,True),
        small=abs(a)<.05,sign=a*b<0,errors={k:abs(z-cfg[k]) for k in ('constant','clock','bond')}))
 if out['trials']:
  def stat(v):
   if not v:return {}
   return {k:dict(worst=max(x['errors'][k] for x in v),median=statistics.median(x['errors'][k] for x in v),passes=sum(x['errors'][k]<.10 for x in v),count=len(v)) for k in ('constant','clock','bond')}
  out['summary']=stat(out['trials']);out['retained']=stat([x for x in out['trials'] if not x['small']]);out['receding']=stat([x for x in out['trials'] if x['d']<0])
  pairs=[dict(d=x['d'],fraction=x['fraction'],change=y['D']-x['D'],small=x['small'] or y['small']) for x in out['trials'] for y in out['trials'] if x['ref']==1 and y['ref']==2 and x['d']==y['d'] and x['fraction']==y['fraction']]
  out['refinement']=pairs
 for x in out['trials']:print(x['ref'],x['fraction'],x['d'],*[round(x[k],6) for k in ('full','blend','D','raw')])
 print(out['checks'],out.get('summary'))
 Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()

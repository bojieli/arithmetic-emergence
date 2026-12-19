from reduce import *
from launch import run
def read(i,stage,points,live):
 path=Path(f'{stage}{i}.bin')
 if live:run(i,stage,points)
 rows=list(struct.iter_unpack('<8d',path.read_bytes()))
 assert len(rows)==42*len(points)
 ans={}
 for j,x in enumerate(points):
  p=prediction(rows[42*j:42*j+42])
  p['carrier']=p['dv']-p['endpoint']
  for k in ('dv','dx','carrier','endpoint'):p[k]*=.032**2
  p['gradient']*=.032
  ans[x]=p
 return ans
def crossing(values,step,k,guess):
 choices=[]
 for a,x in values.items():
  b=a+step
  if b not in values:continue
  y=values[b]
  if x[k]*y[k]>0:continue
  slope=40*(y[k]-x[k])/step
  if slope==0:continue
  root=a/40-x[k]/slope
  choices.append(dict(a=a,b=b,root=root,slope=slope))
 if not choices:return None
 return min(choices,key=lambda q:abs(q['root']-guess))
def solve(i,live):
 cfg=json.loads(Path('predictions.json').read_text())[i//2]
 keys=('dv','gradient','carrier')
 rough=read(i,'rough',list(range(640,1601,40)),live)
 r={k:crossing(rough,40,k,cfg['guess']) for k in keys}
 pts=sorted(set(j for a in r.values() if a for j in range(a['a']-4,a['b']+5)))
 fine=read(i,'fine',pts,live) if pts else {}
 f={k:crossing(fine,1,k,r[k]['root']) if r[k] else None for k in keys}
 roots={k:f[k]['root'] if f[k] else None for k in keys}
 bracket={k:[round(40*roots[k])-2,round(40*roots[k])+2] for k in ('dv','gradient') if f[k]}
 midpoint=round(40*statistics.mean(z for k,z in roots.items() if k!='carrier' and z)) if bracket else round(40*cfg['guess'])
 selected=sorted(set([midpoint-40,midpoint,midpoint+40]+[x for y in bracket.values() for x in y]))
 forecast=read(i,'forecast',selected,live)
 return dict(case=i,rough=r,fine=f,roots=roots,bracket=bracket,midpoint=midpoint,selected=selected,forecast=forecast,points=pts)
if __name__=='__main__':
 import subprocess
 subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
 rows=[solve(i,True) for i in range(4)]
 for x in rows:print(x['roots'],x['selected'])
 Path('frozen.json').write_text(json.dumps(rows,indent=2)+'\n')

from config import *
from array import array
def moments(rows):
 t=[fsum(x) for x in zip(*rows)]
 assert len(t)==10 and t[0]>0 and t[1]>0 and all(isfinite(x) for x in t)
 return dict(theta=t[2]/t[1],Ytheta=t[3]/t[1],eta=t[4]/t[0],Yeta=t[5]/t[0],offset=t[6]/t[0],Yoffset=t[7]/t[0],width=sqrt(t[8]/t[0]-(t[6]/t[0])**2),Ywidth=sqrt(t[9]/t[0]-(t[7]/t[0])**2),flux=t[0])
def compare(signal,off):
 return {k:(v/off[k]-1 if k=='flux' else v-off[k]) for k,v in signal.items()}
def display(key,row):
 print(key,*(round(1.e6*row[k],6) for k in ('theta','eta','offset','width','Ywidth','flux','Ytheta','Yoffset')))
def weak(path):
 rows=[list(map(float,x.split())) for x in path.read_text().splitlines()]
 assert all(len(row)==31 for row in rows)
 out={}
 for gate in (10,7,5):
  def reduce(j):
   return moments([v[1+10*j:11+10*j] for v in rows if abs(v[0]-40/1.0995090485081085)<=gate])
  off=reduce(0)
  result=compare(reduce(2),off)
  out[gate]=dict(off=off,response=result,direct=compare(reduce(1),off))
  display(f'{path.name}-{gate}',result)
 return out
def acquire(key):
 n,d=pairs[key]
 phases,vg=dispersion(d,1)
 T=280*d-1
 log=[tuple(map(int,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert log==trials(key)
 tags=[(o,m) for o,m,s in log if s==-1]
 a=array('d');a.frombytes(Path(key+'.bin').read_bytes())
 if sys.byteorder!='little':a.byteswap()
 assert len(a)==len(tags)*T*20 and all(isfinite(x) for x in a)
 out={}
 for o,m in tags:
  if m==0:continue
  for gate in (10,7,5):
   for j in (0,1):
    def reduce(mode):
     start=20*T*tags.index((o,mode))+10*j
     return moments([a[start+20*t:start+20*t+10] for t in range(T) if abs((t+1)*.2/d-40/vg)<=gate])
    off,active=reduce(0),reduce(1)
    response=compare(active,off)
    label=f'{o}/{gate}'+('/effective' if j else '')
    out[label]=dict(off=off,active=active,response=response)
    display(key+label,response)
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 return out
if __name__=='__main__':
 if sys.argv[1:]==['weak']:
  paths=sorted(Path('.').glob('wave.*.dat'));assert paths
  Path('weak.json').write_text(json.dumps({p.name:weak(p) for p in paths},indent=1))
 else:
  for key in sys.argv[1:] or pairs:acquire(key)

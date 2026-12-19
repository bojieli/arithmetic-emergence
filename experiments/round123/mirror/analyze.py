from config import *
import json
from array import array
from cmath import exp,phase
from math import sqrt,pi
from statistics import fmean
prediction=json.loads(Path('../../round122/width/predictions.json').read_text())['5']['at48']['phase']*48*(1/sqrt(1060)-1/sqrt(2484))
def read(rule,key):
 path=f'{rule}-{key}'
 logs=[tuple(map(float,l.split()[1:])) for l in Path(path+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert logs==list(rows(key).values())
 out={}
 with open(path+'.bin','rb') as f:
  for name in rows(key):
   u=array('d')
   u.fromfile(f,41*64)
   if sys.byteorder!='little':u.byteswap()
   out[name]=[[[complex(u[h],u[h+1]) for h in range(64*t+8*j,64*t+8*j+8,2)] for j in range(8)] for t in range(41)]
  assert not f.read()
 if key=='main':
  out['isolated']=[[out['only'+str(j)][t][j] for j in range(8)] for t in range(41)]
 return out
def measure(data,name,i,pattern):
 indices={'single':[0],'pair':[0,1],'alternate':[2,3],'all':[0,1,2,3]}[pattern]
 def z(t,base):
  return sum(data[t][base+j][i]*exp(-1j*(0 if name=='equal' else j*pi/2+(pi/4 if name=='rotated' else 0))) for j in indices)/len(indices)
 ratio0=z(0,0)/z(0,4)
 track=[-phase((z(t,0)/z(t,4))/ratio0) for t in range(41)]
 endpoint=fmean(track[33:])
 return dict(phase=endpoint,ratio=endpoint/prediction,track=track,
      min_retained=min(abs(z(t,b)/z(0,b)) for t in range(33,41) for b in (0,4)))
def analyze(rule,key):
 data=read(rule,key)
 out={}
 for name,signals in data.items():
  if name.startswith('only') or name=='source':continue
  out[name]={}
  for i,precision in enumerate(('raw','32','36','40')):
   out[name][precision]={p:measure(signals,name,i,p) for p in ('single','pair','alternate','all')}
 if 'source' in data:
  out['source_peak']=max(abs(v[0]) for frame in data['source'] for v in frame)
 Path(f'{rule}-{key}.json').write_text(json.dumps(out,indent=1))
 print(rule,key,{k:round(v['raw']['all']['ratio'],6) for k,v in out.items() if k!='source_peak'},flush=True)
 return out
def report():
 results={}
 for rule in ('cubic','edge','affine'):
  main,off,small=[json.loads(Path(f'{rule}-{key}.json').read_text()) for key in ('main','off','small')]
  ref=main['intact']['raw']['all']['phase']
  def signal(name):return main[name]['raw']['all']['phase']
  out=dict(prediction=prediction,measured=ref,rel_error=ref/prediction-1,
    minimum_retained=main['intact']['raw']['all']['min_retained'],
    precision={bits:main['intact'][bits]['all']['phase']/ref-1 for bits in ('32','36','40')},
    phase_groups={k:v['ratio'] for k,v in main['intact']['raw'].items()},
    no_source=signal('empty')/prediction,zero={k:v['ratio'] for k,v in off['intact']['raw'].items()},
    neutral=signal('neutral')/ref,charged=signal('charged')/prediction,
    overlap=(signal('isolated')-ref)/prediction,
    box=small['intact']['raw']['all']['phase']/ref-1,equal_phases=signal('equal')/prediction,
    rotated=signal('rotated')/ref-1,half_probe=signal('half')/ref-1,
    peak_source_projection=main['source_peak'])
  results[rule]=out;print(rule,out)
 Path('summary.json').write_text(json.dumps(results,indent=1))
if __name__=='__main__':
 if len(sys.argv)==3:analyze(*sys.argv[1:])
 else:
  for rule in ('cubic','edge','affine'):
   for key in ('main','off','small'):analyze(rule,key)
  report()

from pathlib import Path
import sys,json
from array import array
from statistics import fmean
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from analyze import measure
from cases import a0,design
def trials(key):
 return [(5*d,m,s,w) for d in (44,56) for w in (4.5,8.5) for m in ([0,1] if key=='off' else [0,1,2]) for s in [1,-1]]
def args(key):
 rows=trials(key)
 _,_,ar,ai,ac=design(1,True)
 _,_,br,bi,bc=design(2,False)
 print(320,len(rows),a0,.001 if key=='main' else 0,.01,ar,ai,br,bi,*ac,*bc,*sum((list(row) for row in rows),[]))
def read(key):
 logs=[tuple(map(float,line.split()[1:])) for line in Path('affine-'+key+'.log').read_text().splitlines() if line.startswith('trial ')]
 assert logs==trials(key)
 data={w:{} for w in (4.5,8.5)}
 with open('affine-'+key+'.bin','rb') as f:
  for center,m,s,w in trials(key):
   v=array('d')
   v.fromfile(f,41*11)
   if sys.byteorder!='little':v.byteswap()
   data[w][center//5,m,s]=[v[t*11:t*11+11] for t in range(41)]
  assert not f.read()
 return data
def score():
 main,off=read('main'),read('off')
 prev=json.loads(Path('../../round122/width/affine-main.json').read_text())
 pred=json.loads(Path('forecast.json').read_text())
 out={}
 for s,byd in pred.items():
  for dist,tests in byd.items():
   d=int(dist);w=float(s)
   if d==48:
    reference=prev[s]['paired']['mean']
    controls={}
   else:
    reference=measure(main[w],d,1,True)['mean']
    controls=dict(raw=measure(main[w],d,1,False)['mean'],neutral=measure(main[w],d,2,True)['mean'],off=measure(off[w],d,1,True)['mean'])
   result={}
   for k in ('phase','slope','centroid'):
    val=reference[k]
    result[k]=dict(value=val,errors={law:val/a[k]-1 for law,a in tests.items()},ratios={control:a[k]/val for control,a in controls.items()})
   out[s+'@'+dist]=result
 groups={}
 for held in (True,False):
  rows=[r for t,r in out.items() if (t.split('@')[1]!='48')==held]
  report={}
  for k in ('phase','slope','centroid'):
   report[k]={}
   for law in ('taper','bare','continuum'):
    errs=[q[k]['errors'][law] for q in rows]
    report[k][law]=dict(rms=fmean(a*a for a in errs)**.5,max_abs=max(map(abs,errs)))
   print(held,k,report[k])
  groups['blind' if held else 'diagnostic']=report
 Path('summary.json').write_text(json.dumps(dict(rows=out,stats=groups),indent=1))
if __name__=='__main__':
 if len(sys.argv)>1:args(sys.argv[2])
 else:score()

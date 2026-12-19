from pathlib import Path
import sys,json
from array import array
from statistics import fmean
source=Path('../../round119/delayed').resolve()
sys.path.insert(0,str(source))
from analyze import measure,forecasts
from cases import a0,design
widths=[3,4,5,6,7.5,10]
def matrix(ctrl):
 return [(240,m,sign,width) for width in widths for m in ([0,1] if ctrl=='off' else [0,1,2]) for sign in [1,-1]]
def args(ctrl):
 rows=matrix(ctrl)
 _,_,ar,ai,ac=design(1,True)
 _,_,br,bi,bc=design(2,False)
 print(320,len(rows),a0,.001 if ctrl=='main' else 0,.01,ar,ai,br,bi,*ac,*bc,*sum((list(row) for row in rows),[]))
def study(rule,ctrl):
 key=rule+'-'+ctrl
 logs=[tuple(map(float,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert logs==matrix(ctrl)
 data={w:{} for w in widths}
 with open(key+'.bin','rb') as f:
  for center,m,s,w in matrix(ctrl):
   row=array('d')
   row.fromfile(f,41*11)
   if sys.byteorder!='little':row.byteswap()
   data[w][48,m,s]=[row[t*11:t*11+11] for t in range(41)]
  assert not f.read()
 out={}
 for w in widths:
  out[w]=dict(paired=measure(data[w],48,1,True),raw=measure(data[w],48,1,False))
  if ctrl=='main':out[w]['neutral']=measure(data[w],48,2,True)
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 for w in widths:print(key,w,out[w]['paired']['mean'],flush=True)
def report():
 predictions=json.loads(Path('predictions.json').read_text())
 summary={}
 for rule in ['cubic','edge','affine']:
  full=json.loads(Path(rule+'-main.json').read_text())
  off=json.loads(Path(rule+'-off.json').read_text())
  ref=(source/'main.json' if rule=='cubic' else Path('../../round121/edgeprobe/'+rule+'-main.json'))
  baseline=next(r['paired']['mean']['phase'] for r in json.loads(ref.read_text()) if r['d']==48 and r['mode']==1)
  out={'reference_error':full['5']['paired']['mean']['phase']/baseline-1}
  for field in ['phase','slope','centroid']:
   rows={}
   for w in widths:
    n=str(w);pred=predictions[n]['at48'][field]
    observed=full[n]['paired']['mean'][field]
    rows[n]=dict(prediction=pred,observed=observed,error=observed/pred-1,
       raw_error=full[n]['raw']['mean'][field]/pred-1,
       neutral_error=full[n]['neutral']['mean'][field]/pred-1,
       zero_ratio=off[n]['paired']['mean'][field]/pred,
       plane_error=observed/forecasts(48,a0)[field]-1)
   ranking=sorted(rows,key=lambda n:abs(rows[n]['observed']))
   rms=lambda key:fmean(v[key]**2 for n,v in rows.items() if n!='5')**.5
   out[field]=dict(rows=rows,rms=rms('error'),plane_rms=rms('plane_error'),neutral_rms=rms('neutral_error'),raw_rms=rms('raw_error'),
         max_error=max(abs(v['error']) for n,v in rows.items() if n!='5'),order=ranking)
   print(rule,field,out[field]['rms'],out[field]['max_error'],out[field]['plane_rms'],ranking)
  summary[rule]=out
 Path('summary.json').write_text(json.dumps(summary,indent=1))
if __name__=='__main__':
 if sys.argv[1]=='args':args(sys.argv[2])
 elif sys.argv[1]=='summary':report()
 else:study(sys.argv[1],sys.argv[2])

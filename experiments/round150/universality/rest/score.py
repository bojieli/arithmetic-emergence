from pathlib import Path
from strong import *
import json,os
base=Path.cwd()
source=Path('../../../round131/refined').resolve()
os.chdir(source)
sys.path.insert(0,str(source))
import analyze
os.chdir(base)
def run(key):
 analyze.study(key)
 weak=json.loads((source/(key+'.json')).read_text())
 strong=json.loads(Path(key+'.json').read_text())
 out={}
 for b in ('lower','upper'):
  a=weak[b];c=strong[b]
  out[b]=dict(dv=c['dv'],dx=c['dx'],scaled_velocity=c['dv']/a['dv']/1024,
     scaled_position=c['dx']/a['dx']/1024,scaled_gradient=c['gradient_ratio']/a['gradient_ratio']/32,
     point_ratio=c['point_ratio']/1024,static_error=(1+c['velocity_error'])/1024-1,
     continuity=c['continuity'],drift=c['drift'])
  if b+'free' in strong:
   out[b].update(free=strong[b+'free']['dv']/c['dv'],neutral=strong[b+'neutral']['dv']/c['dv'])
 return out
if __name__=='__main__':
 d={k:run(k) for k in ('blend1','blend2','blend1large','blend2large','blend2half')}
 for ref in ('1','2'):
  key='blend'+ref
  for b in ('lower','upper'):
   row=d[key][b]
   row['volume']=d[key+'large'][b]['dv']/row['dv']
   if ref=='2':row['half_source']=4*d[key+'half'][b]['dv']/row['dv']
 print(d)
 Path('summary.json').write_text(json.dumps(d,indent=1))

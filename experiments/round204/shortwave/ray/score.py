from pathlib import Path
import sys,json
sys.path.insert(0,str(Path('..').resolve()))
from analyze import scorer,read,g2
def study(tag):
 data=read(tag)
 t,ray,pot=data[:3]
 out={}
 for i,k in enumerate([0,.5,1,2,4,8,16,32]):
  if not k:continue
  u,d,v,j=data[3+4*i:7+4*i]
  project=scorer(t,u,d)
  measured=project([g2*x for x in j])
  prediction=project([g2*x*r/k**2 for x,r in zip(d,pot)])
  relative=measured['delay']/prediction['delay']-1
  coef=measured['delay']*k**2
  print(tag,k,coef*1e6,relative)
  out[k]=dict(measured=measured,predicted=prediction,relative=relative,coefficient=coef)
 return out
if __name__=='__main__':
 data={k:study(k) for k in sys.argv[1:] or ['coarse','fine']}
 if not sys.argv[1:]:
  data['grid']=data['coarse'][32]['coefficient']/data['fine'][32]['coefficient']-1
  data['ratio']=data['fine'][16]['coefficient']/data['fine'][32]['coefficient']-1
  print(data['grid'],data['ratio'])
  Path('ray.json').write_text(json.dumps(data,indent=1))

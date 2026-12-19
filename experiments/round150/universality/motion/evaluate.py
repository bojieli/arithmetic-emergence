from forecast import *
from statistics import fmean
def read(fname):return json.loads(Path(fname+'.json').read_text())
def compare(key,src):
 vals={}
 for label in src:
  if not label.startswith('1/'):continue
  pct=label[2:]
  a,b=src[label],src['2/'+pct]
  row={}
  for kind in a:
   r={}
   for field in ('dv','dx','lag'):
    u=a[kind][field];v=b[kind][field]
    r[field]=dict(one=u,two=v,relative=2*abs(u-v)/(abs(u)+abs(v)+1e-50))
   row[kind]=r
  vals[pct]=row
 return vals
def momentum(src):
 out={}
 for stride in ('one','five'):
  rows={n:v['intact'][stride] for n,v in src.items() if n.startswith('2/')}
  out[stride]=dict(max_identity=max(q['closure'] for q in rows.values()),
     max_ratio=max(abs(q['total']) for q in rows.values()),ratios={n:q['total'] for n,q in rows.items()})
 return out
def check(key,base):
 n,d,g,T,a,b=params(key)
 source=read(key)
 out=dict(interharmonic=compare(key,source))
 if d==1:out['momentum']=momentum(source)
 if key=='off':
  out['null']={name:r['intact']['dv']/base[name]['intact']['dv'] for name,r in source.items()}
  return out
 target=read('retarded')[key]
 pulses=[float(l.split()[2]) for l in Path(key+'.log').read_text().splitlines() if l.startswith('strength ')]
 assert len(pulses)==5*T*d
 J=.008/d*sum(e[t%4]*a for t,a in enumerate(pulses))/sum(e[t%4]**2 for t in range(len(pulses)))
 observed=read(key+'-raw')['2/0']['1']['start']
 out['field']=dict(launch=T,J=J,strength_ratio=J/target['J'],B=observed['B'],G=observed['G'],
    errors={k:(observed[k]-target[k])/target[k+'0'] for k in ('B','G')})
 out['free_error']=max(abs(v['intact']['free_velocity_error']) for v in source.values())
 out['velocity_ratios']={name:{k:r['dv']/base[name][k]['dv']*(1024 if g==.001 else 4 if a==.025 else 1) for k,r in val.items()} for name,val in source.items()}
 if key in ('main','fine'):
  targets=read('gauss')
  out['finite_prediction']={name:{k:r['dv']/targets[str(d)+'/'+name]['dv']-1 for k,r in val.items()} for name,val in source.items()}
 return out
if __name__=='__main__':
 out={}
 for key in sys.argv[1:] or keys:
  fine=key.startswith('fine')
  out[key]=check(key,read('fine' if fine else 'main'))
  o=out[key]
  if 'field' in o:print(key,o['field'])
  if key in ('main','fine'):
   for pct,row in o['interharmonic'].items():
    print(pct,{k:q['dv'] for k,q in row.items()})
   if key=='main':print(o['momentum'])
 Path('summary.json').write_text(json.dumps(out,indent=1))

from score import *
def relative(a,b):return 2*abs(a-b)/(abs(a)+abs(b)+1.e-40)
def report(key):
 data=json.loads(Path(key+'.json').read_text())
 rest=abs(data['2/0']['intact']['dv'])
 out={}
 out.update(max_initial_error=max(abs(v['intact']['free_velocity_error']) for v in data.values()),
   max_free_drift=max(abs(v['intact']['free_dv']) for v in data.values()),
   max_charge_drift=max(abs(v['intact']['charge_drift']) for v in data.values()))
 rows={}
 def response(r,s,k):
  row=data[f'{r}/{s}']
  return row['intact']['dv']-row['uniform']['dv'] if k=='corrected' else row[k]['dv']
 for speed in (0,25,50,65):
  rec={}
  for k in ('intact','uniform','neutral','corrected'):
   pairs=[(response(r,speed,k),response(r,-speed,k)) for r in (1,2)]
   a,b=pairs
   x,y=.5*sum(a),.5*sum(b)
   rec[k]=dict(plus=[a[0],b[0]],minus=[a[1],b[1]],even=[x,y],rel_even=relative(x,y),
      odd=[.5*(a[0]-a[1]),.5*(b[0]-b[1])],rel_plus=relative(a[0],b[0]),rel_minus=relative(a[1],b[1]))
  rows[speed]=rec
 out['velocity']=rows
 out['max_uniform_asymmetry']=max(abs(r) for v in rows.values() for r in v['uniform']['even'])/rest
 for k in ('two','four'):
  u={n:v['intact'][k] for n,v in data.items() if n.startswith('2/')}
  out[k]=dict(closure=max(row['closure'] for row in u.values()),ratio={n:row['total'] for n,row in u.items()})
 print(key,out['max_free_drift'],out['max_uniform_asymmetry'],out['two'],out['four'])
 for speed,v in rows.items():print(key,speed,v['intact'])
 return out
if __name__=='__main__':
 out={k:report(k) for k in keys}
 Path('summary.json').write_text(json.dumps(out,indent=1))

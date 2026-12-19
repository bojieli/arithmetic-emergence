from timing import *
from array import array
pred=json.loads(Path('prediction.json').read_text())
def study(key):
 recorded=[tuple(map(float,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert recorded==rows(key)
 series={}
 with open(key+'.bin','rb') as f:
  for label in rows(key):
   v=array('d');v.fromfile(f,301)
   if sys.byteorder!='little':v.byteswap()
   series[label]=[x/e[i%4] for i,x in enumerate(v)]
  assert not f.read()
 def trace(d,m,a,paired):
  pos=series[d,m,1,a]
  neg=series[d,m,-1,a] if paired else series[d,m,0,1.]
  return [(x-y)/(.0002*a*(2 if paired else 1)) for x,y in zip(pos,neg)]
 out={}
 for d,m,s,a in rows(key):
  if s!=1:continue
  tag=f'{d}/{m}/{a:g}'
  base=trace(d,0,a,True)
  pulse=trace(d,m,a,True)
  one=trace(d,m,a,False)
  result=timing(pulse,base,d)
  single=timing(one,trace(d,0,a,False),d)
  lower=envelope(d)['linear' if key=='off' else 'earliest']
  no=series[d,m,0,1.]
  residual=max(abs(u/(.0002*a)) for u in no)
  expected=pred[str(d)]
  bound=max(max(abs(u) for u in pulse[:lower]),max(abs(u) for u in one[:lower]))
  out[tag]=dict(paired=result,single=single,arrival_index=next(i for i,u in enumerate(pulse) if abs(u)>1e-12),
    bound=lower,prebound=bound,sender_absent_level=residual,threshold=.5*peak(base,d)[1],
    raw_trigger=max(no)>.5*peak(base,d)[1]*.0002*a,
    free_error=peak(base,d)[0]-expected['free']['peak'],
    geometric_ratio=result['fit']/expected['geometric'])
  print(key,tag,*[round(result[k]*1e6,6) for k in ('fit','peak_shift','fixed','normalized','relative_amplitude')],bound)
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 return out
def summary(data):
 def primary(key):return data[key]['40/1/1']['paired']['fit']
 ref=primary('main')
 factors=dict(large=1,off=1,reverse=1,weak=1024,halfsource=4)
 out=dict(scaled={key:primary(key)/ref*v for key,v in factors.items()},half=data['main']['40/1/0.5']['paired']['fit']/ref,
   max_pre=max(v['prebound'] for rows in data.values() for v in rows.values()),
   max_free=max(abs(v['free_error']) for rows in data.values() for v in rows.values()))
 print(out)
 Path('summary.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 inputs={k:study(k) for k in sys.argv[1:] or keys}
 if not sys.argv[1:]:summary(inputs)

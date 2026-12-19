from clock import *
def run(key):
 d=cases[key][1]
 stream=random.Random(216+1000*list(cases).index(key))
 profile=field(key)
 data={}
 for i,dist in enumerate(radii):
  P=profile(i)
  a=[pulse(d,P,x) for x in range(-2,3)]
  for q in a:q['noise']=noisy(q,stream)
  p=float(infer(D(fsum(q['obs'] for q in a))/5/D(a[0]['ref'])))
  clock=[sector(d,r,P,p) for r in (1,2)]
  data[dist]=dict(sites=a,clock=clock,p=p)
  print(key,dist,'max error %.3g'%max(q['relative'] for q in a),'p %.5g'%p,'clock',*(round(q['relative'],4) for q in clock))
 Path(key+'.json').write_text(json.dumps(data,indent=1))
 return data
def metrics(data):
 rows=[v for tag in ('small','medium','fine') for v in data[tag].values()]
 sites=[q for v in rows for q in v['sites']]
 out=dict(max_detector_error=max(q['difference'] for q in sites),
  count=sum(q['relative']<=.1 for q in sites),max_rms=max(q['relative'] for q in sites),
  counts=[sum(v['clock'][j]['relative']<=.1 for v in rows) for j in range(2)],
  max_clock=max(z['relative'] for v in rows for z in v['clock']),
  size=max(abs(q['target']/r['target']-1) for k,v in data['small'].items() for q,r in zip(v['sites'],data['wide'][k]['sites'])))
 for tag,v in data.items():
  s=[q for y in v.values() for q in y['sites']]
  def bounds(key):return [min(abs(q[key]) for q in s),max(abs(q[key]) for q in s)]
  out[tag]=dict(tolerable=bounds('tolerable'),rms_error=bounds('relative'),target=bounds('target'),
    accuracy={sig:sum(q['noise'][sig][2] for q in s)/(2000*len(s)) for sig in s[0]['noise']},
    signs={sig:sum(q['noise'][sig][1] for q in s)/(2000*len(s)) for sig in s[0]['noise']})
 Path('summary.json').write_text(json.dumps(out,indent=1))
 print(out)
if __name__=='__main__':
 data={tag:run(tag) for tag in sys.argv[1:] or cases}
 if len(data)==4:metrics(data)

from forecast import *
def compare():
 verify('whole')
 early=read('early');out=[]
 trials=params(early,'early')
 for r in trials:
  m,s,k=r['cfg']
  speed=fit(positions(early[m,s,k][50:],12))
  p=math.sqrt(1-speed*speed/(1+.01/s**2))
  r['whole_speed']=speed
  r['schemes']={'global':(p*r['total'],p),'whole_motion_local_energy':(p*r['local'],p)}
 model=oscillator(trials,512)
 rows=json.loads(Path('results.json').read_text())['runs']
 for r,target in zip(trials,rows):
  assert r['cfg']==target['cfg']
  metrics=target['metrics']
  for name,key in r['schemes'].items():
   e=[obs['observed']/fit(y[150:])-1 for obs,y in zip(metrics['early']['slopes'],model[key])]
   r[name]=dict(errors=e,passes=not target['failures'] and max(map(abs,e))<.001)
  r['failures']=target['failures']
  r['late_speed']=target['late_speed']
  out.append(r)
 good=[r for r in out if not r['failures']]
 for name in ['global','whole_motion_local_energy']:
  print(name,len(good),sum(r[name]['passes'] for r in good),[statistics.fmean(abs(r[name]['errors'][i]) for r in good) for i in range(2)] if good else [])
 for name in ['whole_speed','velocity']:
  print(name,statistics.fmean(abs(r[name]-r['late_speed']) for r in out))
 Path('whole.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':compare()

from run import *
def breakdown(cases):
 m={}
 for key in ('scalar','spatial'):
  group=[[r[key] for r in p['records']] for p in cases]
  records=sum(group,[])
  def score(f):
   return [sum(all(f(r) for r in y) for y in group),sum(f(r) for r in records)]
  m[key]={k:score(lambda r:r[k]) for k in ['mean','clock','local','valid']}
  for window in ['full','late']:
   m[key][window]=dict(classes=score(lambda r:r[window]['errors']==0),fine=score(lambda r:r[window]['fine']),errors=sum(r[window]['errors'] for r in records),peak=max(r[window]['peak'] for r in records),rms=statistics.fmean(r[window]['rms'] for r in records))
  for q in ['carrier','tag']:
   m[key][q]={k:max(r[q][k] for r in records) for k in ['drift','whole','local','step']}
 return dict(n=len(cases),**m)
def companion(p):
 name='%d_%d_%d.txt'%(p['s'],p['d'],p['age'])
 ref=rows(Path('spatial'+name))[-601:]
 v=rows(Path('truth'+name))
 y=[signal([t for t in v if t[1]==k],12) for k in [1,2,5,6]]
 z=[[a*cmath.exp(-1j*k*math.pi/4) for a in b] for k,b in zip([1,2,5,6],y)]
 u=signal(ref,5)
 scale=math.sqrt(statistics.fmean(abs(a)**2 for a in u))
 return dict(s=p['s'],age=p['age'],d=p['d'],amplitude=max(abs(abs(a)/abs(b)-1) for line in z for a,b in zip(line,u)),complex=max(abs(a-b) for line in z for a,b in zip(line,u))/scale,opposite=max(abs(a-b) for line,t in zip(z[:2],z[2:]) for a,b in zip(line,t))/scale)
def main():
 cases=json.loads(Path('results.json').read_text())
 assert len(cases)==18
 data={'all':breakdown(cases),'companion':[companion(p) for p in cases]}
 for k in ['s','d','age']:
  for a in sorted(set(q[k] for q in cases)):
   data[f'{k}{a}']=breakdown([q for q in cases if q[k]==a])
 Path('summary.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
 print('case, scalar and spatial exact classes/fine/average/clock/local')
 for key,v in data.items():
  if key=='companion':continue
  print(key,*[[m['full']['classes'][0],m['full']['fine'][0],m['mean'][0],m['clock'][0],m['local'][0]] for m in [v['scalar'],v['spatial']]])
 for k in ['amplitude','complex','opposite']:print(k,max(p[k] for p in data['companion']))
if __name__=='__main__':main()

from analyze import *
from pathlib import Path
def check(grid):
 roots=[Path('../../round1128/width/compact'),Path('../../round1132/speed/compact')] if grid=='base' else 2*[Path('../../round1140/wide/compact')]
 if grid in ('half','both'):
  roots=[Path('../../round1147/wide/compact') if grid=='half' else Path('../../round1150/wide/compact')]*2
 streams=[]
 for path,tag in zip(roots,['rest','wide']):
  d=np.load('readings/'+grid+tag+'.npz')
  f=np.load(path/(tag+'-modes.npz'))['nominal']
  q=f[:,5]+1j*f[:,6]
  assert np.max(abs(q-d['nominalq']))<1e-11
  c=np.load(path/(tag+'-centroid.npz'))
  assert np.max(abs(d['direct']-c['center']))<1e-10
  assert np.max(abs(phase(d['directq'])-(c['phase']-c['phase'][0])))<1e-8
  assert np.allclose(d['fixed'][8],d['nominalq'])
  assert min(float(d[k]) for k in ['slack','budget','width'])>0
  streams.append(d)
 for file in [grid,grid+'-offset']:
  for r in csv.DictReader(open(file+'.csv')):
   name=r['name']
   def read(d,vel):
    if r['Z']:
     Z=int(r['Z']);q=d['fixed'][Z+8]
     correction=m*vel*Z if name=='aligned' else 0
     x=t*vel
    else:
     n=7987 if name=='causal' else 8001
     q=d[name+'q'][:n]
     correction=0;x=d[name][:n]
    p=np.r_[0,np.cumsum(np.angle(q[:-1]*q[1:].conj()))]-correction
    return p,np.r_[0,np.sqrt(1-np.diff(x)**2).cumsum()]
   p,S=read(streams[0],0.)
   q,T=read(streams[1],.5)
   A=PchipInterpolator(p,S,extrapolate=False)(q)
   j=np.arange(2000,len(T));i=np.searchsorted(T,T[j]-1000,'right')-1
   j=j[i>=2000];i=i[i>=2000]
   assert int(r['n'])==sum(i-1999)
   for mode,sign in [('low',-1),('high',1)]:
    v=sign*(A-(1+float(r[mode])*1e-6)*T)
    err=np.max(v[j]-np.minimum.accumulate(v[2000:])[i-2000])
    assert abs(err)<2e-7,(name,err)
 print(grid,'nominal q, direct centroid position and phase match archives, cone and all slope extrema checked')
if __name__=='__main__':
 for grid in sys.argv[1:]:check(grid)

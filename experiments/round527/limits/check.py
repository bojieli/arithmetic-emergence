from collections import defaultdict
import csv,numpy as np
def data(path):
 return list(csv.DictReader(open('../../'+path)))
s=data('round523/freefall/scores.csv')
print('phase averaged B moving, h=2,dt=.05,R=108')
def rms(x):return np.mean(np.array(x)**2)**.5
res=[]
for tag in 'acd':
 for D in ('220','260','300'):
  a=[r for r in s if (r['source'],r['D'],float(r['h']),float(r['dt']),int(r['N']),float(r['R']),float(r['step']))==(tag,D,2,.05,32,108,1)]
  assert len(a)==3 and len(set(r['j'] for r in a))==3
  raw,k,y,e,o=np.array([[float(r[j]) for j in ('raw','K','matched','delta','delta_odd')] for r in a]).T
  res.append([np.mean(z) for z in (raw,k,y,e,o)])
  print(tag,D,'K matched SD evenErr oddErr rel_even% rel_odd%',*np.round([k.mean(),y.mean(),y.std(),e.mean(),o.mean(),100*e.mean()/abs(k.mean()),100*o.mean()/abs(k.mean())],4))
print('nine means RMS(raw,K,matched,evenErr,oddErr)',np.round([rms(z) for z in np.array(res).T],5))
p=data('round509/distance/retarded.csv')
for side in ('0','1'):
 for kind in ('pair','reverse'):
  for D in ('220','260','300'):
   a=[r for r in p if (r['p'],r['side'],r['kind'],r['D'],float(r['dt']),r['width'],r['start'])==('ab',side,kind,D,.05,'40','900')]
   assert len(a)==5
   d=np.array([float(r['corrected']) for r in a])*1e6
   k=np.mean([float(r['kinetic']) for r in a])*1e6
   print('AB',side,kind,D,'point mean SD K SD%K',*np.round([d.mean(),d.std(),k,100*d.std()/abs(k)],4))

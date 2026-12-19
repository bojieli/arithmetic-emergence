from pathlib import Path
import numpy as np, math
def get(s):
 z=np.load(Path('../../round1103/moving/compact')/(s+'.npz'))['nominal']
 return np.array([-math.atan2(b,a) for a,b in z[:,:2]],dtype=np.longdouble)
def phase(s):
 p=np.unwrap(get(s))
 assert np.all(np.diff(p)>0) and np.max(np.diff(p))<1
 return p-p[0]
for ref,name in [('rest','moving'),('timer','timem'),('finer','finem'),('wider','widem'),('symr','symm')]:
 p=phase(ref);q=phase(name)
 edge=-2*np.pi
 margin=10
 timegap=10
 lines=Path('cover-'+name+'.txt').read_text().splitlines()
 for row in lines:
  lo,hi,a,b,i,j=row.split();a,b,i,j=map(int,[a,b,i,j])
  assert min(a,i)>=2000 and max(b,j)<=8000
  A=b-a
  assert A>=1000 and j>i
  # v = 1/5, duration B=(j-i)sqrt(24)/5, compare by squaring
  assert 24*((j-i)*1999)**2>25*(A*2001)**2
  low=p[a]-q[i];high=p[b]-q[j]
  assert abs(low-float(lo))<1e-8 and abs(high-float(hi))<1e-8
  margin=min(margin,edge-low)
  assert low<edge<high
  edge=high
  timegap=min(timegap,(j-i)*math.sqrt(.96)*.9995-A*1.0005)
 margin=min(margin,edge-2*np.pi)
 assert margin>1e-8
 print(name,len(lines),'minimum overlap radians',float(margin),'minimum duration conflict',timegap)

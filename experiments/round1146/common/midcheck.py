from pathlib import Path
import numpy as np,sys
from refit import dataset
def check(group,stride,eps):
 def read(tag):
  root={'midtime':'1161/wide' if tag=='wide' else '1161/pair','middle':'1148/space','time':'1140/wide','half':'1147/wide' if tag=='wide' else '1138/spatial','joint':'1150/wide'}[group]
  x=np.load(Path('../../round'+root+'/compact/'+tag+'-modes.npz'))['nominal']
  p=np.arctan2(-x[:,6].astype(np.longdouble),x[:,5].astype(np.longdouble))
  y=np.unwrap(p);assert np.all(np.diff(y)>0)
  return y-y[0]
 p,q=read('rest'),read('wide')
 limit=2*np.pi;edge=-limit;least=999.;conflict=999.
 chain=Path(f'offset-{group}-{stride}-{eps}.txt').read_text().splitlines()
 for line in chain:
  low,hi,a,b,i,j=line.split();a,b,i,j=map(int,[a,b,i,j])
  assert 2000<=i<j<=8000 and 2000<=a<b<=8000 and min(b-a,(j-i)*np.sqrt(.75))>=1000
  assert i%stride==0 and j%stride==0
  assert (2*(b-a)*(10**6-eps))**2>3*((j-i)*(10**6+eps))**2
  dl=p[b]-q[j];dh=p[a]-q[i]
  assert abs(dl-float(low))<1e-8 and abs(dh-float(hi))<1e-8
  assert dl<edge<dh
  least=min(least,edge-dl)
  edge=dh
  conflict=min(conflict,(b-a)*(1-eps/1e6)-(j-i)*np.sqrt(.75)*(1+eps/1e6))
 least=min(least,edge-limit)
 assert least>1e-8
 print(group,'verified',len(chain),'phase overlap',float(least),'min age conflict',conflict)
if __name__=='__main__':check(sys.argv[1],1,500)

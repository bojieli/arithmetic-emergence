from pathlib import Path
from itertools import accumulate
import math,hashlib,json
def phase(a):
 return list(accumulate([math.remainder(y-x,math.tau) for x,y in zip(a,a[1:])],initial=0.))

def fit(y):
 n=len(y)
 return 12*sum((i-(n-1)/2)*t for i,t in enumerate(y))/(.4*n*(n*n-1))
def verify(name):
 for line in Path(name+'.sha256').read_text().splitlines():
  h,p=line.split()
  assert hashlib.sha256((Path(name).parent/p).read_bytes()).hexdigest()==h

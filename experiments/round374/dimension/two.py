import numpy as np
from score import law
from itertools import combinations
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import radial
def run(args):return radial.run(args,traces=True)
def check(data):
 for d,e in combinations(sorted(data),2):
  def conv(r,x):
   h=np.arange(229)
   f=law(r,r+h)
   f[:,0]*=.5
   return np.array([np.convolve(x,w)[148:229] for w in f])
  a=conv(d,data[e]);b=conv(e,data[d])
  aa=a/np.linalg.norm(a,axis=1)[:,None];bb=b/np.linalg.norm(b,axis=1)[:,None]
  err=np.linalg.norm(aa-bb,axis=1)
  yield (d,e,0,err.argmin()+2,*err)
  for gain in [1,.95,1.05]:
   norm=lambda z:np.linalg.norm(z,axis=1)
   err=2*norm(gain*a-b)/(norm(gain*a)+norm(b))
   yield (d,e,gain,err.argmin()+2,*err)
if __name__=='__main__':
 args=[(n,h,s,rise) for n in range(2,6) for h in [.5,.25] for s,rise in [(4,0),(8,0),(16,0),(8,24),(8,64)]]
 with ProcessPoolExecutor(8) as pool:
  for z,rec in zip(args,pool.map(run,args)):
   for line in check(rec):print(*z,*line)
 for species,ds in [(1,[128,160,192,240]),(2,[128,160,192])]:
  for i in [5,7,1,3]:
   data={}
   for d in ds:
    path='pairsecond/tmain' if species==2 else {192:'imagecheck/twide',240:'holdout/tholdout'}.get(d,'pairbudget/tmain')
    b,a,c=[np.loadtxt(f'{path}_{d}_{j}.dat') for j in [0,1,-1]]
    x=(b[:,i+1]-b[:,i+9])/(b[:,i]+b[:,i+8])-.5*(a[:,i+1]/a[:,i]+c[:,i+1]/c[:,i])
    data[d]=x[d-100:d+129]
   for line in check(data):print(3,0,species,i,*line)

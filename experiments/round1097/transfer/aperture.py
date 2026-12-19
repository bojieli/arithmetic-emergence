import numpy as np
from score import target
def ratio(x):
 def pair(v):
  w=np.hanning(len(v));w/=w.sum()
  return np.linalg.norm(np.exp(-2j*np.outer(target,np.arange(len(v))))@(w[:,None]*v),axis=1)
 early=pair(x[5000:30000]);late=pair(x[35000:60000])
 d=(late/early)
 print('early',early,'late',late,'changes',d,'ratio',d[1]/d[0])
 return d[1]/d[0]
def summary(data):
 results={}
 for tag in data:
  print(tag)
  results[tag]=ratio(data[tag])
 double=results['original']/results['wide']
 print('double ratio',double,'sign target',.55<double<.85)
if __name__=='__main__':
 summary({p:np.fromfile(p+'.wave').reshape(60001,12)[:,2:4] for p in ['wide','original','second']})

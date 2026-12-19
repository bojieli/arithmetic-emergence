from detune import *
from concurrent.futures import ThreadPoolExecutor
def tasks():
 for mode,lag in [('norm',377),('source',618)]:
  run.mode=mode
  raw.cache_clear()
  yield mode,lag
def metrics(x):
 a=x[:,2400:]
 return [dict(mode=i,peak32=max(abs(y[64:]-y[:-64]))*1e6/32,rms=np.sqrt(np.mean(y*y)),age=max(abs(y))) for i,y in enumerate(a)]
def launch():
 for profile,lag in tasks():
  with ThreadPoolExecutor(4) as pool:list(pool.map(run.solve,[(h,lag,s,3072) for h in [.25,.5] for s in [1,-1]]))
def evaluate(prior):
 rows=[];allrows=[]
 for profile,lag in tasks():
  for h in [.25,.5]:
   if prior:
    x=odd(h,0)
    z=.5*(x+np.pad(x[:,:-2*lag],((0,0),(lag*2,0))))
   else:
    z=odd(h,lag)
    for sign in [1,-1]:
     b=raw(h,lag,sign)
     for method in ['positive','raw']:
      t,T,y=residual(h,lag,sign,method)
      for i,v in enumerate(y):allrows.append(dict(profile=profile,lag=lag,h=h,sign=sign,method=method,mode=i,**score(t,T,v),launch=min(b['inner']/b['non'][0]),current=min(b['inner']/b['non']),drift=max(abs(b['total']/b['total'][0]-1))))
   for w in metrics(z):rows.append(dict(profile=profile,lag=lag,h=h,**w))
 save('forecast' if prior else 'retuned',rows)
 if allrows:save('retuned_all',allrows)
if __name__=='__main__':
 import sys
 if 'launch' in sys.argv:launch()
 else:evaluate('prior' in sys.argv)

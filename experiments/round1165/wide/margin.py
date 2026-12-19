from witness import read
import numpy as np,sys
sys.path.insert(0,'../../round1146/common')
import common,verify
from pathlib import Path
def data(tag):
 return read(tag)+(delta if tag=='wide' else 0),np.arange(8001)*(1. if tag=='rest' else np.sqrt(.75))
common.raw=verify.raw=data
for delta in [-.036,.044,.084,.15,.23,.31]:
 key='tables/margin'+str(delta)
 if common.solve(['rest','wide'],499,key):
  d=np.load(key+'.npz')
  for name in ['rest','wide']:
   p,t=common.get(name)
   print(delta,name,verify.table_score(np.interp(p,d['x'],d['y']),t))
  break
 print('lower bound',delta,verify.cycle(Path(key+'.cycle'),False))

import analyze as a
import numpy as np,sys,json
from pathlib import Path
name=next(Path('../ae1516').glob('*_3701.raw'))
sys.argv=['analyze.py',str(name),'0.6666666666666666','.0625','3701']
raw=np.memmap(name,dtype='<f8',mode='r',shape=(58801,5,388))
# Use the same archived .008 trajectory in every slot.
a.np.memmap=lambda *args,**kwargs:np.broadcast_to(raw[:,3:4],raw.shape).copy()
result=a.sample(name)
assert all(x==result['rows'][0] for x in result['rows'])
print(json.dumps(result,allow_nan=False))

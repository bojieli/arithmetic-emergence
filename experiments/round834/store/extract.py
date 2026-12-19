import numpy as np,csv
out=np.zeros((8,2,125),int)
found=set()
with open('../../round828/store/primary.txt') as f:
 for row in csv.DictReader(f,delimiter=' '):
  if int(row['seed'])>=8 or any(float(row[k])!=v for k,v in dict(eq=0,eta=.9,ticks=16,window=6,sweep=10).items()):continue
  idx=int(row['seed']),int(row['sensor'])
  assert idx not in found and abs(float(row['initial'])-sum(float(row[key]) for key in ['E','cash','heat']))<1e-10
  out[idx]=np.frombuffer(bytes.fromhex(row['path']),'u1')
  found.add(idx)
assert len(found)==16
np.savez('paths.npz',paths=out)

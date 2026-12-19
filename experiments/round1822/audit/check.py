from pathlib import Path
import numpy as np
import itertools
def differences(h,name):
 d=Path('../../round1820/'+name+h if name in ('zero','one') else '../../round1821/'+name+'_'+h)
 readings=[]
 for scale in ['1.25','1.5']:
  responses=[]
  for e in ('0','.08','-.08'):
   raw=np.loadtxt(d/f'phase-{scale}-{h}-{e}.txt')
   assert np.array_equal(raw[:,0],np.arange(2401)/2)
   angle=np.unwrap(np.arctan2(raw[:,2:13:2],raw[:,1:13:2]),axis=0).reshape(-1,3,2)
   if e=='0':
    rest=angle
    rate=(angle[500]-angle[100])/200
   else:
    diff=angle-rest
    responses.append((diff[1260:2301]-diff[500])/rate)
  readings.append(np.array(responses))
 readings=np.concatenate(readings,axis=-1)
 i,j=np.triu_indices(4,1)
 return readings[:,:,:,i]-readings[:,:,:,j]
for h in ['.125','.0625']:
 x=differences(h,'one')
 for name,y in [('one',x),('zero',differences(h,'zero'))]:
  # Exhaustive comparison over every eligible time interval, with no optimizer.
  peak=np.zeros((2,3,6))
  for i in range(y.shape[1]-64):
   err=abs(y[:,i+64:]-y[:,i:i+1])/(np.arange(64,y.shape[1]-i)[None,:,None,None]*.5)
   peak=np.maximum(peak,err.max(axis=1))
  print(h,name,'late ppm',peak.max(axis=(0,2))*1e6,flush=True)
 lo=differences(h,'0.9')-x
 hi=differences(h,'1.1')-x
 rel=np.linalg.norm(lo+hi,axis=(1,3))/np.linalg.norm(hi,axis=(1,3))
 print(h,'reversal %',rel.max()*100,flush=True)
 assert rel.max()<.006

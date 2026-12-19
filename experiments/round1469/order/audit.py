from pathlib import Path
import base64,subprocess
code="""
import numpy as np,json
from pathlib import Path
from measure import mass
def ages(probe):
 p=Path(f'1.75_1_0.125_478_{probe}_3301.raw')
 a=np.memmap(p,mode='r',dtype='<f8',shape=(9601,5,388))
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]+(a[:,:,10:13:2]-1j*a[:,:,9:13:2])/mass
 inc=np.angle(z[1:]*z[:-1].conj()).astype(np.longdouble)
 assert np.min(inc)>0 and np.max(inc)<np.pi
 return np.cumsum(inc[2400:],axis=0)[2799:]*1200/np.sum(inc[:2400],axis=0)
a,b=ages(1),ages(2)
assert np.max(abs(a[:,[0,3,4]]-b[:,[0,3,4]]))==0
x=[0,2,-2,10,-10]
data=np.concatenate((a[:,:3],b[:,1:3]),axis=1)
knots=np.array(json.loads(Path('tables.json').read_text())['site29400'])
gain=np.array(json.loads(Path('gains.json').read_text())['site'][:2])
def transform(age):
 y=age*gain
 result=[]
 for j in [0,1]:
  i=np.searchsorted(knots[:,j],y[:,j])-1
  t=(y[:,j]-knots[i,j])/(knots[i+1,j]-knots[i,j])
  result.append((1-t)*knots[i].mean(axis=1)+t*knots[i+1].mean(axis=1))
 return np.array(result).T
for target,j in [(20,3),(-20,4)]:
 weights=[np.prod([np.longdouble(target-u)/(v-u) for u in x if u!=v]) for v in x]
 pred=transform(np.sum(data*np.array(weights)[None,:,None],axis=1))
 delta=pred-transform(a[:,j])
 err=np.maximum(abs(delta).max(axis=1),abs(delta[:,0]-delta[:,1]))
 print(target,weights,err.max(),err[-1])
 assert err.max()<2e-7 and err[-1]<6e-8
"""
subprocess.run(['mier-connect','ssh','cloudml','--','cd /dev/shm/ae1443 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | python3'],check=True)

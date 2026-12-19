from transfer import *
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys
mode=sys.argv[1]
def file(tag,w,u,a):return f'data/{tag}{w}_{u}_{a}_400'
def go(job):
 w,u,a=job
 n=file(mode,*job)
 cmd=['./extend',u,1,1,.05,0,w,a,400] if mode=='approx' else ['./full',1,0,w,.009208151015845567,1,.05,a,400,u]
 with open(n,'wb') as out,open(n+'.log','wb') as e:
  subprocess.run(list(map(str,cmd)),stdout=out,stderr=e,check=True)
def calc(tag,w,u):
 inv=PchipInterpolator(read(w,u) if tag=='approx' else full(w,u),np.arange(80101)/10,extrapolate=False)
 def get(a):
  n=file(tag,w,u,a)
  if tag=='approx':
   v=np.fromfile(n).reshape(-1,5);q=v[:,1]+1j*v[:,2]
  else:q=np.fromfile(n,complex)
  return inv(phase(q)[50000:80001:10])
 x=(get(.001)-get(-.001))/2
 assert np.isfinite(x).all()
 return x
if mode in ['approx','truth']:
 with ThreadPoolExecutor(3) as pool:list(pool.map(go,[(w,u,a) for w in [60,80] for u in [0,1] for a in [.001,-.001]]))
for w in (60,80):
 x=calc('approx',w,1)-calc('approx',w,0)
 if mode=='approx':np.save(f'pred{w}.npy',x)
 print(w,'pred',peak(x))
 if mode!='approx':
  np.testing.assert_array_equal(x,np.load(f'pred{w}.npy'))
  y=calc('truth',w,1)-calc('truth',w,0)
  print('actual',peak(y),'difference',peak(x-y),'relative',abs(peak(x)[0]/peak(y)[0]-1))

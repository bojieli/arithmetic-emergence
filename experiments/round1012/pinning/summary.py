from phase import *
sys.path.insert(0,'../../round943/center')
from demod import demod
sys.path.insert(0,'../../round969/walk')
import init as actual
def meas(n,tag):
 key=dict(pure='p',mixed='m',weak='l')[tag]
 name,h=cfg[n][:2] if n!=1004 else ('body',.04)
 p=Path(f'../../round{n}/{name}/rest_{key}200_{str(h)[1:]}_720_2.txt')
 if not p.exists():return np.nan
 a=np.loadtxt(p).reshape(-1,2,3,10)[:,0,1]
 if len(a)<681:return np.nan
 t=np.arange(480,681)
 return np.polyfit(t,demod(a[:,3]/c,a[:,6])[0][t],1)[0]
def series(a,den):
 z=(a[:,1]-a[:,0])/.8*(-580*c/den)
 E=z.sum(-1);K=z[:,0]
 return np.c_[E,E-K,E-2*K,z]
for n0 in [969,990,1004,985]:
 n=990 if n0==1004 else n0;k=int(n0==1004)
 for tag in ['pure','mixed','weak']:
  if k and tag!='pure':continue
  _,x=actual.profile(tag);x=x.reshape(2,125,-1);x-=x.mean(1,keepdims=True)
  assert abs(x-profile(tag,0).transpose(0,2,1)).max()<1e-12
  a=np.load(f'init_{n}_{tag}.npz')
  y=np.load(f'../../round1001/gauge/{n}_{tag}_2.npz')['x']
  assert abs(a['a'][0]-y[[8,3],:4]).max()<1e-6
  den=y[0,:4].sum()
  b=a['a'][1:,k];o=a['o'][2::2]
  print(n0,tag,'obs',meas(n0,tag))
  print('grad eppm',np.round((b[1::2]-b[::2]).sum(1)/(2*o*den)*1e6,5))
  for m in ['base','restored','coord']:
   if m=='base':a=np.array([np.load(f'{tag}_{n}_{j}.npy') for j in range(17)])
   elif Path(f'{m}_{tag}_{n}.npy').exists():a=np.load(f'{m}_{tag}_{n}.npy')
   else:continue
   z=series(a[:,:,k],den)
   print(m,'initial E V V-K, avg E V V-K, avg K graph radial axial',*['%.8f'%u for u in np.r_[z[0,:3],z.mean(0)]])

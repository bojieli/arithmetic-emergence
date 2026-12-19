from score import *
sys.path.append('../../round1116/timestep')
from free import sample
def estimate(v):
 q=Path('free_'+str(v)+'.npy')
 if not q.exists(): np.save(q,sample(v,.5,.05,n=1800,N=400 if v else 320))
 y=np.load(q)[1]
 x=np.load(f'../../round1116/timestep/free/1_0.05_{v}.npy')[1]
 return -np.unwrap(np.angle(y))+np.unwrap(np.angle(x))
c=read(base)
z=measure('coarse',c)[0]
f=c+np.array([estimate(v) for v in (0,.3)])
p=measure('transfer',f)[0]
print('interval changes',windows(tau+p-z))
if Path('compact/axial.npz').exists():
 y=measure('fine',read(Path('compact')))[0]
 print('forecast error',windows(tau+y-p))

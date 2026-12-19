from score import *
def p(h,dt,v):
 q=np.load(f'../../round1116/timestep/free/{h}_{dt}_{v}.npy')[1]
 return -np.unwrap(np.angle(q))
d=read(base);f=read(Path('compact'))
trial=d+np.array([p(1,.05,v)-p(1,.1,v) for v in [0,.3]])
z=inverse(*f);a=inverse(*trial)
print('maximum absolute predicted versus measured interval discrepancy',windows(tau+a-z))

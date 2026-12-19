from score import *
def p(h,dt,v):
 q=np.load(f'../../round1116/timestep/free/{h}_{dt}_{v}.npy')[1]
 return -np.unwrap(np.angle(q))
d=read(base)
for h,dt in [(1,.1),(1,.05),(1,0),(0,0)]:
 trial=d+np.array([p(h,dt,v)-p(1,.1,v) for v in [0,.3]])
 measure('free transfer '+str(h)+' '+str(dt),trial)

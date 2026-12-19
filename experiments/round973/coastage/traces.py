"""Recompute R946 with full center channels, including the neutral incident gradient."""
from pathlib import Path
src=Path('../../round946/impulse/high.py').read_text().split('np.savez_compressed')[0]
src=src.replace("'./higher'","'../../round946/impulse/higher'")
exec(src)
y=data[2][0]
rest=A[:,0][:,cl]
mon=z[:,-65:][:,cl]
u=np.clip((t-225)/150,0,1)
inc=-.2*u**2*(1-u)**2
grad=y[:,None]*(B[:,0][:,cl]+inc[:,None])
second=(-A[:,2]+16*A[:,1]-15*A[:,0])[:,cl]/(6*h*h)
move=.5*y[:,None]**2*second
np.savez_compressed(f'finite_{tag}.npz',rest=rest,mon=mon,grad=grad,move=move,x=y,age=sum(data[2][2:]))

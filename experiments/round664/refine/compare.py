from pathlib import Path
import numpy as np
def score(p):
 d=np.loadtxt(p)
 assert d.shape==(20001,11) and np.all(np.isfinite(d)) and np.all(d[:,0]==np.arange(20001)*500)
 e=d[:,6]
 return np.array([e[-200:].mean()/np.median(e[60:81]),e[-200:].mean()/np.mean(e[60:81]),e[-200:].mean()*4*np.pi])
for p in sorted(Path('.').glob('*_.025.txt')):
 b=Path('../../round654/formation' if p.name.startswith(('gaussian','random')) else '../../round659/rotation')/p.name.replace('025.txt','05.txt')
 x,y=score(b),score(p)
 print(p.name,x,y,'median change pp',100*(y[0]-x[0]))

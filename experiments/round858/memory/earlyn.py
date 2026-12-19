from pathlib import Path
import sys
exec(Path('long.py').read_text().split('raw=')[0].replace('T*.58','T*1.16'))
exec('x,y='+Path('fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
def front(t):
 v=np.clip(t/60,0,1)
 return np.array([60*v**4*(2.5+v*(-3+v))+np.maximum(t-60,0),v**3*(10+v*(-15+6*v))])
I=-.0031655*(front(r-150)-front(r-270))/(2*np.maximum(r,1))
Z=[]
for a in [0,1,-1,.25,-.25]:
 raw=subprocess.check_output(['./nonlinear',str(L),*map(str,[h,dt,T])],input=idx.astype('i').tobytes()+(f+a*I[:,None,:]).tobytes())
 Z.append(np.frombuffer(raw,'d').reshape(T+1,65)[:,cl])
 print(tag,a,'done',flush=True)
t=np.arange(T+1)
def phase(x):
 y=x.reshape(T+1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 return np.r_[0,np.cumsum(np.angle(np.sum(y[:-1].conj()*y[1:],1)))]
ph=np.array([phase(z) for z in Z])
ages=(CubicSpline(ph[0],t)(ph)-t)*1e6
np.savez(f'earlyn_{tag}_{h}_{dt}_{T}.npz',phase=ph,ages=ages)

import sys,subprocess,numpy as np
sys.path.insert(0,'../../round962/rotor')
from same import w,links,pop,T,c,ids
def word(n,seed):
 rng=np.random.default_rng(abs(seed))
 if seed<0:return rng.integers(0,125,n)
 r=rng.integers(0,1024,125) if seed else np.zeros(125,int)
 p=0;z=[]
 for _ in range(n):
  z.append(p);v=pop(r[p]);r[p]+=1;p=links[p,2*v]
 if seed==0:assert np.array_equal(z[:len(w)],w[:n])
 return np.array(z)
for n,step in [(1500,.4),(3000,.4),(6000,.4),(3000,.2)]:
 for seed in [0,37,71,-37]:
  h=6/n;nt=int(np.ceil(2/h/step))
  r=word(n,seed)
  raw=subprocess.check_output(['./pulse',str(n),str(nt),'0'],input=ids.astype('i').tobytes()+T[r].astype('d').tobytes())
  y=np.frombuffer(raw,'d').reshape(n,125).mean(1)
  assert np.isfinite(y).all()
  x=(np.arange(n)-n//2)*h
  z=.5*np.maximum(0,1-((abs(x)-2*c)/.35)**2)**6
  m=abs(x)>1
  v=abs(x[m])@(y[m]**2)/(2*(y[m]@y[m]))
  peaks=[abs(x[np.argmax(y*(x*sign>0))])/2 for sign in (1,-1)]
  print(n,nt,seed,'counts spread bulk peak± error leakage',np.ptp(np.bincount(r,minlength=125)),v,*peaks,np.linalg.norm(y-z)/np.linalg.norm(z),np.sum(y[abs(x)>.35+2*c+.04]**2)/(y@y),flush=True)
  np.savez(f'pulse{n}_{nt}_{seed}.npz',x=x,y=y,target=z)

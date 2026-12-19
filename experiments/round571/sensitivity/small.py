from finite import *
def branch(job):
 name,L,N=job
 raw=np.load(glob.glob('../../round494/moving/rawm'+('0.407' if name=='weak' else '0.394')+'*_0.npz')[0])
 r,w=raw['r'][:L],float(raw['w'])
 X=raw['A'][:L,:2*N+1].copy()
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]**2
 Q=(2*w*.5*weights*F*X**2*r[:,None,None]**2).sum()
 X,w,_=solve(X,r,w,1,Q)
 vals=[]
 for m in (0,1):
  for delta in (1e-7,1e-6,1e-5,5e-5):
   v=[]
   for c in (1-delta,1+delta):
    try:
     Y,z,_=solve(X,r,w,(1/c if m else c)**2,Q/(c**3 if m else 1))
     v.append(z)
    except Exception:v.append(np.nan)
   vals.append((v[1]-v[0])/w/(2*delta))
 print(name,L,N,'freq',w,'slopes',*vals,flush=True)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as p:list(p.map(branch,[('weak',400,N) for N in (3,4)]+[("weak",1000,4),('weak',800,3)]))

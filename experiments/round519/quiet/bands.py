from design import *
from scipy.optimize import differential_evolution,least_squares
freq=2j*np.pi/periods4
def score(w):
 times=np.cumsum(np.r_[0,w])
 z=np.mean(np.exp(times[:,None]*freq),axis=0)
 return np.r_[z.real,z.imag]
for n in [4,5,6,7,8,9,10]:
 candidates=[]
 for j in range(120):
    s=least_squares(lambda x: np.r_[score(x),np.sum(x)*.000001],np.random.default_rng(j).uniform(320,570,n-1),bounds=(320,810),max_nfev=400)
    x=s.x
    candidates.append((max(abs(score(x)))+.000005*sum(x),x))
 best=min(candidates,key=lambda a:a[0])[1]
 delay=np.rint(np.cumsum(np.r_[0,best])).astype(int)
 print(n,delay,weight(delay,periods4),flush=True)

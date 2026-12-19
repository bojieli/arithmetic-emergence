from cross import *
def sample(job):
 n,seed=job
 out=[]
 for cond,d in enumerate(gen(n,seed)):
   a=b[d]
   def ctrl(k,p):
     s=(a[k]-b.mean())
     phi=[(s**l).mean() for l in [1,2,3]]
     phi.extend([(s*np.roll(s,1,axis=i)).mean() for i in range(3)])
     phi.append((s*np.roll(s,2,axis=2-k)).mean())
     phi.extend([(a[i]-b.mean()).mean()for i in range(3)if i!=k])
     return phi
   diag=solve(a)
   xx=solve(a.transpose(0,3,2,1))
   yy=solve(a[[1,0,2]].transpose(0,3,1,2))
   out.append([n,seed,cond,diag,xx,yy,*ctrl(0,0),*ctrl(1,0)])
 return out
if __name__=='__main__':
 jobs=[(n,seed) for n,k in [(16,128),(24,160),(32,128),(48,64),(64,32),(80,8)]for seed in range(2200,2200+k)]
 with ThreadPoolExecutor(4) as pool:
    for rows in pool.map(sample,jobs):
        for row in rows:print(*row)
        sys.stdout.flush()

from run import *
def solve(a):
 r=np.zeros(2)
 it=solver(a.shape[-1],np.ascontiguousarray(a),r,2e-5)
 assert r[1]<2e-5 and it<2000
 return r[0]
def test(job):
 n,seed=job
 out=[]
 for cond,d in enumerate(gen(n,seed)):
    a=b[d]
    # physical X along first indexed axis. Reorder axes for solver X along last.
    xx=solve(a.transpose(0,3,2,1))
    yy=solve(a[[1,0,2]].transpose(0,3,1,2))
    out.append([n,seed,cond,xx,yy])
 return out
if __name__=='__main__':
 jobs=[(n,seed) for n,k in [(12,512),(16,320),(24,192),(32,128),(48,48),(64,24)]for seed in range(k)]
 with ThreadPoolExecutor(4) as pool:
    for rows in pool.map(test,jobs):
        for row in rows:print(*row)
        sys.stdout.flush()

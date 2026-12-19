from generator import *
solver=ct.CDLL('./solver.dylib').solve
vec=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
solver.argtypes=(ct.c_int,vec,vec,ct.c_double);solver.restype=ct.c_int
def task(job):
 n,seed=job
 out=[]
 for cond,d in enumerate(gen(n,seed)):
    a=b[d]
    z=np.zeros(2)
    it=solver(n,a,z,2e-5)
    assert z[1]<2e-5 and it<2000
    x=a[0];y=x-b.mean()
    ctrl=[y.mean(),(y**2).mean(),(y**3).mean(),(y*np.roll(y,1,axis=2)).mean(),(y*np.roll(y,2,axis=2)).mean(),(a[1:].mean()-b.mean()),(y*np.roll(y,1,axis=0)).mean()+(y*np.roll(y,1,axis=1)).mean()]
    out.append([n,seed,cond,z[0],z[1],it,*ctrl])
 return out
if __name__=='__main__':
 jobs=[(n,seed) for n,k in [(12,512),(16,320),(24,192),(32,128),(48,48),(64,24),(96,4)]for seed in range(k)]
 with ThreadPoolExecutor(4) as p:
    for rows in p.map(task,jobs):
        for row in rows:print(*row)
        sys.stdout.flush()

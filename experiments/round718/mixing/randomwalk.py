from cell import *
# random offsets start uniformly; increments are iid primitive left translations
# compare exact stationary variance and empirical spread over all labels, averaging histories
def sample(count=1000):
 random=np.random.default_rng(71845)
 r=(1/b);center=r-r.mean()
 P=np.eye(N)-2*M
 # right walk M; coefficient schedule uses LEFT hops
 idx=indices(steps.values())
 P=np.eye(N)[idx].mean(axis=0)
 m,U=np.linalg.eigh(P)
 print('spectrum edges',m[0],m[-2],m[-1])
 mask=m<.999999999
 m=m[mask]; power=(center@U[:,mask])**2/N
 print('stationary asymptotic variance',power@((1+m)/(1-m)))
 # cumulative visits on label starting at identity
 state=random.integers(0,N,size=count)
 cum=np.zeros((count,N),int)
 shift=indices(G)
 idx=np.array(idx)
 print('length exact_rms measured_rms speedRMS median_max_error percentile95_max_error')
 for j in range(1,8193):
    cum[np.arange(count),state]+=1
    if j in (32,128,512,2048,8192):
        v=power@((j*(1+m)/(1-m)-2*m*(1-m**j)/(1-m)**2)/j**2)
        C=cum@r[shift]/j
        err=np.abs(1/np.sqrt(C)-1/np.sqrt(r.mean()))
        print(j,v**.5,np.sqrt(((C-r.mean())**2).mean()),np.sqrt((err**2).mean()),*np.quantile(err.max(axis=1),[.5,.95]))
    state=idx[random.integers(0,4,size=count),state]
if __name__=='__main__':sample()

from sums import *
n=32;J=[2,4,8];k=2*np.pi*np.arange(n)/n
v=symbol(k);L=v[:,None,None]+v[None,:,None]+v[None,None,:];L[0,0,0]=np.inf
amp=1/np.sqrt(L)
rng=np.random.default_rng(400)
def obs(q):
 fields=[q,q*q]
 for d in [1,5]:
    x,y=[(np.roll(q,-d,i)-np.roll(q,d,i))/(2*d) for i in (0,1)]
    fields.extend([x*x-y*y,2*x*y])
 return np.stack([abs(np.fft.fft(f.sum((0,1)))[J])**2/n**3 for f in fields],axis=1)
data=np.array([obs(np.fft.ifftn(amp*np.fft.fftn(rng.normal(size=L.shape))).real) for i in range(2048)])
expected=evaluate(n,J)[:,1:]
print('ratio to analytic',data.mean(0)/expected)
z=(data.mean(0)-expected)/(data.std(0,ddof=1)/np.sqrt(len(data)))
print('sampling standard errors',z)
assert abs(z).max()<5

from ensemble import *
w,u=np.linalg.eigh(P)
w=w[:-1];u=u[:,:-1]
R=V@V.T
F=V@H@V.T
q=F.diagonal()
A=(1/T)*c**2-1
z=u.T@A
allmetric=sum((v@v.T)**2 for v in Vblocks)/N
def cov(n):
    weights=(1+w)/(1-w)-2*w*(1-w**n)/(n*(1-w)**2)
    return z.T@(weights[:,None]*z)/N
def pred(n):
    covar=cov(n)
    return [np.trace(covar)/N/2,np.sqrt(q@covar@q)/2,np.sqrt(np.sum((F*R-np.outer(q,q))*covar))/2,np.sqrt(np.sum(allmetric*covar))/2]
print('q spread',q.min(),q.max(),'sqrt length asymptotic constants neutral bias*n, projected RMS, W RMS, all RMS',pred(10**12))
print('L scaled asympt, empirical, success all1 count, species count, coherent 95pct error, RMS W 95pct')
lens=[125,250,500,1000,2000,4000,8000,16000,32768]
for n in lens:
    y=np.loadtxt(f'samples{n}.txt')
    print(n,*np.round(pred(n),7),*(np.round([y[:,0].mean()*n,*np.sqrt(n*np.mean(y[:,[1,3,10]]**2,axis=0))],7)),np.sum(y[:,9]<.01),np.sum(y[:,11]<.01),np.quantile(y[:,5],.95),np.quantile(y[:,3],.95))
# finite frequency exact in homogenized medium. H0 energy fraction in original positive-frequency launch polarization at t=160.
def finite(d):
    k=.407/(np.sqrt(3)*c)
    w,O=np.linalg.eigh(M+k*k*np.diag(d))
    wt=np.diag(O.T@F@O)
    actual=abs(wt@np.exp(1j*160*np.sqrt(w)))**2
    exact0=np.sqrt(w[0])/k
    v=fast(d)
    return [actual,v[8],exact0/np.sqrt(d.mean())-1]
for n,d in sample(lens,1024,np.random.default_rng(815)):
    if n not in [125,250,2000,32768]:continue
    x=np.array([finite(y)for y in d[:256]])
    print(n,'exact vs Wblock overlap, neutral phase speed bias, quantiles 5,50,95',np.quantile(x,[.05,.5,.95],axis=0))
for r in [769,770,771]:
    print('control',r,finite(1/(1/table(r)[1]).mean(0)))

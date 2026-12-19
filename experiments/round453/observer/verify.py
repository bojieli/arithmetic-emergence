from invisible import *
rng=np.random.default_rng(4532)
def energy(X):
    A=X[u]@c
    return .25/4*(((A[None,:]*A[nb].conj()).imag)**2).sum()
Y=1+rng.normal(size=n)*.2
V=rng.normal(size=n)
slope=-(force(Y,.25)-force(Y,0))@V
for h in [1e-4,1e-5,1e-6]:
    print('gradient error',h,abs((energy(Y+h*V)-energy(Y-h*V))/(2*h)-slope))
p,q,w,z=np.indices((5,)*4).reshape(4,n)
idx=lambda *a:np.ravel_multi_index(a,(5,)*4,mode='wrap')
for perm in [idx(p+2,q-1,w+3,z+1+2*q),idx(p,q,-w,z),idx(-p,q,w,-z),idx(q,p,w,p*q-z)]:
    print('invariance',abs(energy(Y)-energy(Y[perm])))
def early(a,k,rate,t):
    prev=a
    cur=a+force(a,k)/(2*rate**2)
    for _ in range(1,round(t*rate)):
        prev,cur=cur,2*cur-prev+force(cur,k)/rate**2
    return cur[0]
X=initial((o,.125),(x+i,.125))
Y=initial((o,.12),(i,-.21),(j,.05),(x,.08),(y,.15),(b,-.06),(x+i,-.14))
null,truth=[run(Y,k,256,4)[0]-1 for k in (0,.25)]
for rate in [256,512,1024]:
    vals=[]
    for t in [1/8,1/16,1/32]:
        vals.append(-2*(early(X,.25,rate,t)-early(X,0,rate,t))/t**2/(.125**3*c[1].imag**2))
    khat=(4*vals[-1]-vals[-2])/3
    pred=run(Y,khat,256,4)[0]-1
    print(rate,vals,khat,pred,abs((truth-pred)/(truth-null)))
